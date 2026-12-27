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
api_count: 1
apis:
- description: API documentation for Pramana's digital pathology platform
  name: Pramana API
  slug: pramana-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/pramana/hosts/pramana-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pramana-hosts.yml
- group: other
  href: https://artifacts.apis.io/pramana/vendors/pramana-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pramana-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.pramana.ai/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.pramana.ai/cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pramana.ai/
- group: auth
  href: https://artifacts.apis.io/pramana/security/pramana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pramana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pramana.ai/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.pramana.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evidentscientific.com/en/legal/privacy
coverage:
  checked: '2026-12-20'
  detail: Developer portal provides documentation but no machine‑readable OpenAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://developers.pramana.ai/cloud/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Pramana provides autonomous digital pathology solutions, offering modular whole slide imaging systems that integrate AI-driven analysis, scalable hardware, and cloud-based workflows to improve accuracy and efficiency for clinical and research laboratories worldwide.
layout: provider
modified: '2026-12-19'
name: Pramana
nav: Providers
network: true
overview: 'Pramana is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Pathology, Whole Slide Imaging, Healthcare, and Edge AI.


  Pramana''s developer surface includes documentation and 8 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.25
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pramana Domain Security
  slug: pramana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pramana
tags:
- Digital Pathology
- Whole Slide Imaging
- Healthcare
- Edge AI
website: https://www.pramana.ai/
---
