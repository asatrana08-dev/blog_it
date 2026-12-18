<template>
  <main class="about-page">
  <div class="page">

    

    

      <section class="about-hero">

        <div class="about-text">
          <span class="hero-label">
            Обо мне
          </span>

          <h1>
            Привет! Я изучаю<br>
            <span>веб-разработку.</span>
          </h1>

          <p>
            Это мой личный IT-блог, где я публикую заметки
            о программировании, разбираю технологии и сохраняю
            полезные материалы, с которыми сталкиваюсь во время
            разработки.
          </p>
        </div>

        <div class="about-avatar">
          <div class="avatar-circle">
            &lt;/&gt;
          </div>
        </div>

      </section>

      <section class="about-section">

        <div class="about-section-title">
          <span>СТЕК</span>
          <h2>С чем я работаю</h2>
        </div>

        <div class="skills-grid">

          <div class="skill-card">
            <span class="skill-number">01</span>
            <h3>Python</h3>
            <p>
              Основной язык для backend-разработки
              и серверной логики.
            </p>
          </div>

          <div class="skill-card">
            <span class="skill-number">02</span>
            <h3>Django</h3>
            <p>
              Backend, работа с базой данных
              и REST API.
            </p>
          </div>

          <div class="skill-card">
            <span class="skill-number">03</span>
            <h3>Nuxt</h3>
            <p>
              Frontend приложения и взаимодействие
              с Django API.
            </p>
          </div>

          <div class="skill-card">
            <span class="skill-number">04</span>
            <h3>Git</h3>
            <p>
              Контроль версий и сохранение истории
              разработки проекта.
            </p>
          </div>

        </div>

      </section>

      <section class="about-project">

        <div>
          <span class="project-label">
            ТЕКУЩИЙ ПРОЕКТ
          </span>

          <h2>DevSpace.</h2>

          <p>
            Персональный блог, построенный на Django REST
            Framework и Nuxt. Backend отвечает за данные
            и API, а Nuxt — за пользовательский интерфейс.
          </p>
        </div>

        <NuxtLink to="/" class="project-button">
          Смотреть блог →
        </NuxtLink>

      </section>

    


  </div>
  </main>
</template>