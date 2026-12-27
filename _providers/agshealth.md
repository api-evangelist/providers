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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/agshealth/well-known/agshealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agshealth-well-known.yml
- group: other
  href: https://artifacts.apis.io/agshealth/hosts/agshealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agshealth-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agshealth.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agshealth.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://www.agshealth.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.agshealth.com/blog/
- group: auth
  href: https://artifacts.apis.io/agshealth/security/agshealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agshealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agshealth.com
coverage:
  checked: '2026-12-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract discovered at known API hosts.
  evidence:
  - status: error
    url: https://api.agshealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Agshealth provides a digital health platform that connects patients, providers, and insurers through a suite of APIs. The service offers scheduling, telehealth visits, medical record access, and billing integration, aiming to improve care coordination and reduce administrative overhead. By exposing RESTful endpoints, Agshealth enables developers to build custom health applications, integrate with electronic health record systems, and automate insurance claim workflows. The platform emphasizes security, compliance with healthcare regulations, and scalability for large provider networks.
image: https://www.agshealth.com/wp-content/uploads/2022/10/AGS-Health-Revenue-to-realize-your-vision.jpg
layout: provider
modified: '2026-12-06'
name: Agshealth
nav: Providers
network: true
overview: 'Agshealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, and Platform.


  Agshealth''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 7.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 41.1
    operational_transparency: 0.0
  previous_composite: 8.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agshealth/agshealth-2026-12-08T091952.png
security:
- kind: domain-security
  name: Agshealth Domain Security
  slug: agshealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agshealth
tags:
- Company
- Health
- Digital Health
- Platform
website: https://agshealth.com
---
