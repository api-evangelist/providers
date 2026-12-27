---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Svexa licenses its health and human performance algorithms (e.g. Irma integrated personalised training, Passport long-term performance profile) to business clients, typically delivered through an API.
  name: Svexa Human Performance API
  slug: svexa-human-performance-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/svexa/hosts/svexa-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/svexa-hosts.yml
- group: build
  href: https://artifacts.apis.io/svexa/integrations/svexa-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/svexa-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/svexa/security/svexa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/svexa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://svexa.com
- group: company
  title: ''
  type: About
  url: https://svexa.com/about-svexa/
- group: other
  title: ''
  type: Solutions
  url: https://svexa.com/solutions/
- group: company
  title: ''
  type: Newsroom
  url: https://svexa.com/news/
- group: operate
  title: ''
  type: Support
  url: https://svexa.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://svexa.com/jobs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://svexa.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://svexa.com/terms-of-service-and-acceptable-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/svexa
coverage:
  checked: '2026-12-24'
  detail: Svexa's algorithms are "typically delivered to business clients through an API", but the only developer-facing surface, the Algorithm Kiosk at kiosk.svexa.com, is a cart you share with Svexa's team to start a conversation; no API reference, base URL or OpenAPI/AsyncAPI/GraphQL contract is published on svexa.com or kiosk.svexa.com.
  evidence:
  - status: 200
    url: https://svexa.com/algorithm-kiosk-browse-svexas-performance-algorithms/
  - status: 200
    url: https://kiosk.svexa.com/
  - status: 404
    url: https://kiosk.svexa.com/openapi.json
  - status: 404
    url: https://github.com/svexa
  reason: sales-gate
  state: gated
created: '2026-12-22'
description: Svexa is a B2B human performance and health intelligence company that licenses its algorithms via APIs to clients in sports, health and beyond. Its products integrate training, performance and recovery data with biological and psychological profiles to deliver individualized, actionable recommendations, including the IRMA integrated platform, Ellida endurance training plans, Nòtt sleep optimization, Thrud strength training, Seidur AI coach, readiness and overtraining detection algorithms. Customers include wearables makers, sports tech platforms, pro teams and federations, corporate wellness and military programs. Svexa was founded in the Stanford community and has offices in the USA (Delaware), Stockholm, Sweden and Gdansk, Poland.
image: https://svexa.com/wp-content/uploads/2023/03/svexa-og-rectange.png
layout: provider
modified: '2026-12-24'
name: Svexa
nav: Providers
network: true
overview: 'Svexa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Performance, Sports Technology, Health, and Artificial Intelligence.


  Svexa''s developer surface includes support and 11 more developer resources.'
plans:
- name: Svexa Plans Pricing
  plan_count: 0
  slug: svexa-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Svexa Rate Limits
  slug: svexa-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 12.1
      score: 6.5
      weight: 0.15
    base: 13.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Svexa Domain Security
  slug: svexa-domain-security
  summary_line: TLSv1.3 · DMARC
slug: svexa
tags:
- Company
- Human Performance
- Sports Technology
- Health
- Artificial Intelligence
- Fitness
- Wearables
- Training
website: https://svexa.com
---
