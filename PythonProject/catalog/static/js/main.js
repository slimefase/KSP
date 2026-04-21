document.addEventListener('DOMContentLoaded', () => {
    const themeBtn = document.createElement('button');
    themeBtn.innerText = 'Сменить тему';
    themeBtn.id = 'themeToggle';

    const headerElement = document.querySelector('h2');
    headerElement.insertAdjacentElement('afterend', themeBtn);

    const infoBtn = document.createElement('button');
    infoBtn.innerText = 'Информация';
    themeBtn.insertAdjacentElement('afterend', infoBtn);

    const buttonStyle = {
        padding: '10px',
        width: '140px',
        cursor: 'pointer',
        fontSize: '14px',
        border: 'none',
        borderRadius: '5px',
        marginRight: '10px',
        marginBottom: '15px',
        textAlign: 'center'
    };

    Object.assign(themeBtn.style, buttonStyle, {
        backgroundColor: '#333',
        color: 'white'
    });

    Object.assign(infoBtn.style, buttonStyle, {
        backgroundColor: '#e0e0e0',
        color: '#000'
    });

    let isDark = false;
    themeBtn.addEventListener('click', () => {
        isDark = !isDark;
        const links = document.querySelectorAll('a');

        if (isDark) {
            document.body.style.backgroundColor = '#2c3e50';
            document.body.style.color = '#ecf0f1';
            themeBtn.style.backgroundColor = '#ecf0f1';
            themeBtn.style.color = '#2c3e50';

            links.forEach(link => {
                link.style.color = '#ffffff';
            });
        } else {
            document.body.style.backgroundColor = '#fff';
            document.body.style.color = '#000';
            themeBtn.style.backgroundColor = '#333';
            themeBtn.style.color = 'white';

            links.forEach(link => {
                link.style.color = '';
            });
        }
    });

    const modalOverlay = document.createElement('div');
    Object.assign(modalOverlay.style, {
        position: 'fixed',
        top: '0',
        left: '0',
        width: '100%',
        height: '100%',
        backgroundColor: 'rgba(0,0,0,0.7)',
        display: 'none',
        justifyContent: 'center',
        alignItems: 'center',
        zIndex: '1001'
    });

    const modalContent = document.createElement('div');
    Object.assign(modalContent.style, {
        backgroundColor: '#fff',
        color: '#000',
        padding: '20px',
        borderRadius: '8px',
        minWidth: '300px',
        textAlign: 'center'
    });

    const modalHeader = document.createElement('h3');
    modalHeader.innerText = 'Уведомление';

    const modalText = document.createElement('p');
    modalText.innerText = 'Приветствуем в каталоге игр!';

    const closeButton = document.createElement('button');
    closeButton.innerText = 'Закрыть';
    Object.assign(closeButton.style, {
        marginTop: '15px',
        padding: '8px 12px',
        cursor: 'pointer'
    });

    modalContent.appendChild(modalHeader);
    modalContent.appendChild(modalText);
    modalContent.appendChild(closeButton);
    modalOverlay.appendChild(modalContent);
    document.body.appendChild(modalOverlay);

    infoBtn.addEventListener('click', () => {
        modalOverlay.style.display = 'flex';
    });

    closeButton.addEventListener('click', () => {
        modalOverlay.style.display = 'none';
    });
});