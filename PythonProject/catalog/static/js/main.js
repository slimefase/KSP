document.addEventListener('DOMContentLoaded', () => {
    const themeBtn = document.createElement('button');
    themeBtn.innerText = 'Сменить тему';
    const infoBtn = document.createElement('button');
    infoBtn.innerText = 'Информация';

    const headerElement = document.querySelector('h2');
    if (headerElement) {
        headerElement.insertAdjacentElement('afterend', infoBtn);
        headerElement.insertAdjacentElement('afterend', themeBtn);
    }

    const buttonStyle = {
        padding: '10px', width: '140px', cursor: 'pointer',
        fontSize: '14px', border: 'none', borderRadius: '5px',
        marginRight: '10px', marginBottom: '15px', textAlign: 'center'
    };
    Object.assign(themeBtn.style, buttonStyle, { backgroundColor: '#333', color: 'white' });
    Object.assign(infoBtn.style, buttonStyle, { backgroundColor: '#e0e0e0', color: '#000' });

    themeBtn.addEventListener('click', () => {
        const isDark = document.body.style.backgroundColor === 'rgb(44, 62, 80)';
        const links = document.querySelectorAll('a');
        if (!isDark) {
            document.body.style.backgroundColor = '#2c3e50';
            document.body.style.color = '#ecf0f1';
            links.forEach(link => link.style.color = '#ffffff');
        } else {
            document.body.style.backgroundColor = '#fff';
            document.body.style.color = '#000';
            links.forEach(link => link.style.color = '');
        }
    });

    const modalOverlay = document.createElement('div');
    Object.assign(modalOverlay.style, {
        position: 'fixed', top: '0', left: '0', width: '100%', height: '100%',
        backgroundColor: 'rgba(0,0,0,0.7)', display: 'none', justifyContent: 'center',
        alignItems: 'center', zIndex: '1001'
    });

    const modalContent = document.createElement('div');
    Object.assign(modalContent.style, {
        backgroundColor: '#fff', color: '#000', padding: '20px', borderRadius: '8px',
        width: '450px', maxHeight: '80vh', overflowY: 'auto', position: 'relative'
    });

    const modalText = document.createElement('div');
    const closeBtn = document.createElement('button');
    closeBtn.innerText = 'Закрыть';
    closeBtn.style.marginTop = '15px';

    modalContent.appendChild(modalText);
    modalContent.appendChild(closeBtn);
    modalOverlay.appendChild(modalContent);
    document.body.appendChild(modalOverlay);

    function getGameDetails(gameId) {
        const deferred = $.Deferred();

        modalText.innerText = 'Загрузка данных...';
        modalOverlay.style.display = 'flex';

        $.ajax({
            url: `/ajax/get-detail/${gameId}/`,
            method: 'GET',
            success: function(data) {
                if (data.error) {
                    deferred.reject(data.error);
                } else {
                    deferred.resolve(data);
                }
            },
            error: function() {
                deferred.reject('Ошибка сетевого соединения');
            }
        });

        return deferred.promise();
    }

    document.querySelectorAll('.ajax-detail-link').forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const gameId = this.dataset.id;
            const promise = getGameDetails(gameId);

            $.when(promise)
                .done(function(data) {
                    let content = `
                        <h2 style="margin-top:0">${data.title}</h2>
                        <p><strong>Жанр:</strong> ${data.genre}</p>
                        <p><strong>Цена:</strong> ${data.price} руб.</p>
                        <hr>
                        <h4>Данные разработчика</h4>
                        <p><strong>Студия:</strong> ${data.developer}</p>
                        <p><strong>Страна:</strong> ${data.country}</p>
                        <hr>
                        <h4>Скриншоты</h4>
                    `;
                    if (data.screenshots && data.screenshots.length > 0) {
                        data.screenshots.forEach(src => {
                            content += `<img src="${src}" style="width:100%; margin-bottom:10px; border-radius:4px;">`;
                        });
                    } else {
                        content += '<p>Скриншоты отсутствуют</p>';
                    }
                    modalText.innerHTML = content;
                })
                .fail(function(error) {
                    modalText.innerHTML = `<p style="color:red;">Ошибка: ${error}</p>`;
                })
                .always(function() {
                    console.log('Запрос завершен');
                });
        });
    });

    infoBtn.addEventListener('click', () => {
        modalText.innerHTML = '<h3>Уведомление</h3><p>Приветствуем в каталоге игр!</p>';
        modalOverlay.style.display = 'flex';
    });

    closeBtn.addEventListener('click', () => modalOverlay.style.display = 'none');
});