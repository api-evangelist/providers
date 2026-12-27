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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/sirka/llms/sirka-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sirka-llms.txt
- group: other
  href: https://artifacts.apis.io/sirka/hosts/sirka-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sirka-hosts.yml
- group: build
  href: https://artifacts.apis.io/sirka/integrations/sirka-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sirka-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/sirka/security/sirka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sirka-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sirka.io/
- group: company
  title: ''
  type: Blog
  url: https://sirka.co.id/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sirka.co.id/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sirka.co.id/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sirka.co.id/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://sirka.co.id/personal-data
coverage:
  checked: '2026-12-23'
  detail: Sirka (PT Sejuta Kawan Sehat) is a consumer metabolic clinic whose site sirka.co.id, its sitemap and its llms.txt list only treatment, clinic, doctor, corporate-wellness and referral pages with no developer docs or API reference, and api.sirka.io answers only a bare health-check JSON at its root.
  evidence:
  - status: 200
    url: https://sirka.co.id/
  - status: 200
    url: https://sirka.co.id/sitemap.xml
  - status: 200
    url: https://sirka.co.id/llms.txt
  - status: 200
    url: https://api.sirka.io/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sirka is an Indonesian metabolic clinic operated by PT Sejuta Kawan Sehat (Y Combinator backed) offering doctor-guided weight loss care (GLP-1 injection and oral prescription therapy), metabolic care for diabetes, PCOS, hypertension, cholesterol, GERD and gout, a consumer app, clinics in BSD and Kelapa Gading, and a corporate employee wellness program. It publishes no public developer API.
image: https://sirka.co.id/og/home.png
layout: provider
modified: '2026-12-23'
name: Sirka
nav: Providers
network: true
overview: 'Sirka is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Weight Loss, Metabolic Care, Diabetes, Men''s Health, and Clinics.


  Sirka''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 12.1
      score: 13.7
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.64
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sirka Domain Security
  slug: sirka-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sirka
tags:
- Weight Loss
- Metabolic Care
- Diabetes
- Men's Health
- Clinics
- Indonesia
website: https://www.sirka.io/
---
