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
  href: https://artifacts.apis.io/cytel/llms/cytel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cytel-llms.txt
- group: agent
  href: https://artifacts.apis.io/cytel/well-known/cytel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cytel-well-known.yml
- group: other
  href: https://artifacts.apis.io/cytel/hosts/cytel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cytel-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cytel.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cytel.com/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cytel.com/
- group: auth
  href: https://artifacts.apis.io/cytel/security/cytel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cytel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cytel.com
coverage:
  checked: '2026-12-13'
  detail: Developer portal pages are served as a JavaScript SPA, preventing machine‑readable extraction of specs.
  evidence:
  - status: 200
    url: https://developer.cytel.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Cytel is a clinical research organization providing software and data analysis solutions for the pharmaceutical and biotech industries. It offers a platform that supports trial design, data capture, statistical analysis, and reporting, helping clients accelerate drug development and improve decision-making. The company emphasizes regulatory compliance, data integrity, and advanced analytics to deliver insights throughout the clinical trial lifecycle.
image: https://cytel.com/wp-content/uploads/2023/01/cytel-logo.png
layout: provider
modified: '2026-12-13'
name: Cytel
nav: Providers
network: true
overview: 'Cytel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clinical Research, Software, Data Analysis, Pharma, and Biotechnology.


  Cytel''s developer surface includes documentation and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 12.1
      score: 13.8
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cytel Domain Security
  slug: cytel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cytel
tags:
- Clinical Research
- Software
- Data Analysis
- Pharma
- Biotechnology
website: https://cytel.com
---
