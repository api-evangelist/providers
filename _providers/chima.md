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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.withchima.com/security
- group: other
  href: https://artifacts.apis.io/chima/hosts/chima-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chima-hosts.yml
- group: other
  href: https://artifacts.apis.io/chima/vendors/chima-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chima-vendors.yml
- group: build
  href: https://artifacts.apis.io/chima/packages/chima-packages.yml
  title: ''
  type: SDKs
  url: packages/chima-packages.yml
- group: build
  href: https://artifacts.apis.io/chima/packages/chima-packages.yml
  title: ''
  type: Packages
  url: packages/chima-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withchima.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.withchima.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withchima.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.withchima.com/news
- group: start
  title: ''
  type: Login
  url: https://app.withchima.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.withchima.com/blog
- group: auth
  href: https://artifacts.apis.io/chima/security/chima-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chima-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/chima/security/chima-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chima-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withchima.com/
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: 0
    url: https://api.withchima.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Chima provides a generative AI platform for enterprises, automating complex business functions with Human Reasoning Systems powered by AI. The company positions itself as enabling the Intelligent Enterprise, offering AI agents that transform entire systems, integrate with existing workflows, and deliver advanced reasoning capabilities across various domains.
image: https://cdn.prod.website-files.com/6768ea2356c25a3a9939e95a/6779eebf3388b2ebd96e878b_preview.png
layout: provider
modified: '2026-12-13'
name: Chima
nav: Providers
network: true
overview: 'Chima is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Enterprise, and Automation.


  Chima''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.17
      facet: regulatory
      mean: 17.9
      score: 19.0
      weight: 0.15
    base: 16.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Chima Domain Security
  slug: chima-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Chima Trust Center
  slug: chima-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: chima
tags:
- Company
- Artificial Intelligence
- Generative AI
- Enterprise
- Automation
website: https://www.withchima.com/
---
