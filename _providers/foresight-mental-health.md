---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/foresight-mental-health/security/foresight-mental-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foresight-mental-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foresightmentalhealth.com/
- group: company
  title: ''
  type: About
  url: https://foresightmentalhealth.com/about/
- group: company
  title: ''
  type: Blog
  url: https://foresightmentalhealth.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://foresightmentalhealth.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://foresightmentalhealth.com/patient-information/contact-us/
- group: start
  title: ''
  type: Login
  url: https://pp-wfe-102.advancedmd.com/account/logon
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foresightmentalhealth.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://foresightmentalhealth.com/about/join-our-team/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ForesightMentalHealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/foresightmentalhealth
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/foresight-mental-health-stock
- group: agent
  href: https://artifacts.apis.io/foresight-mental-health/llms/foresight-mental-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foresight-mental-health-llms.txt
- group: other
  href: https://artifacts.apis.io/foresight-mental-health/privacy/foresight-mental-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/foresight-mental-health-privacy-policy.yml
coverage:
  checked: '2026-08-16'
  detail: Foresight Mental Health buys its clinical technology rather than shipping it — scheduling runs on Zocdoc and the patient portals belong to AdvancedMD (California) and athenahealth (elsewhere), so there is no first-party API to document; no api./developer./docs./app./portal. hostname resolves in DNS, every /.well-known/ path 404s, and the only machine-readable documents on foresightmentalhealth.com are a Yoast-generated llms.txt, the sitemap index and the marketing site's stock WordPress core REST API at /wp-json/.
  evidence:
  - status: 200
    url: https://foresightmentalhealth.com/llms.txt
  - status: 200
    url: https://foresightmentalhealth.com/wp-json/
  - status: 404
    url: https://foresightmentalhealth.com/openapi.json
  - status: 404
    url: https://foresightmentalhealth.com/swagger.json
  - status: 404
    url: https://foresightmentalhealth.com/graphql
  - status: 404
    url: https://foresightmentalhealth.com/api-docs
  - status: 404
    url: https://foresightmentalhealth.com/.well-known/agent-card.json
  - status: 404
    url: https://foresightmentalhealth.com/.well-known/agent.json
  - status: 404
    url: https://foresightmentalhealth.com/.well-known/security.txt
  - status: 404
    url: https://foresightmentalhealth.com/mcp
  reason: no-developer-program
  state: none
created: '2026-08-16'
description: 'Foresight Mental Health is a Berkeley, California technology-enabled outpatient behavioral health organization founded in 2018 by UC Berkeley computer science students Doug Hapeman and Matt Milford to widen access to insurance-covered therapy and psychiatry. It delivers virtual and in-person care through its own clinics in California and Georgia plus partner locations in Arizona, Florida and Texas, covering psychiatry and medication management, individual and couples therapy (CBT, DBT-informed care, EMDR, ACT, Gottman Method, play therapy), child and adolescent services, a maternal mental health program, ADHD/IVA-2 CPT testing, intensive outpatient services in California and transcranial magnetic stimulation in Georgia. The company acquired Psychiatric Addictive Curative Therapies (PACT) Atlanta and has raised roughly $17.7M across pre-seed through Series C with investors including Polaris Partners. Its clinical technology stack is bought rather than built and patient-facing:
  scheduling runs through Zocdoc and the patient portals are operated by third parties — AdvancedMD for California patients and athenahealth elsewhere. Foresight publishes no developer program, no API documentation, and no machine-readable API contract; the only machine-readable documents on its host are a Yoast-generated llms.txt, a sitemap index and the marketing site''s stock WordPress core REST API at /wp-json/.'
image: https://foresightmentalhealth.com/wp-content/uploads/2023/04/foresight-logo-green.png
layout: provider
modified: '2026-08-16'
name: Foresight Mental Health
nav: Providers
network: true
overview: 'Foresight Mental Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Mental Health, Behavioral Health, and Telehealth.


  Foresight Mental Health''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 12.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foresight-mental-health/foresight-mental-health-2026-09-02T145535.png
security:
- kind: domain-security
  name: Foresight Mental Health Domain Security
  slug: foresight-mental-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: foresight-mental-health
tags:
- Company
- Healthcare
- Mental Health
- Behavioral Health
- Telehealth
- Psychiatry
- Therapy
- Digital Health
- Outpatient-Care
- Insurance
website: https://foresightmentalhealth.com/
---
