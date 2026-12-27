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
  href: https://artifacts.apis.io/aggors-com/llms/aggors-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aggors-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/aggors-com/well-known/aggors-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aggors-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aggors-com/hosts/aggors-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aggors-com-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aggors.com/developer
- group: auth
  href: https://artifacts.apis.io/aggors-com/security/aggors-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aggors-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aggors.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aggors.com/developer/docs
- group: docs
  title: ''
  type: APIReference
  url: https://aggors.com/merchant-evidence-api
- group: start
  title: ''
  type: GettingStarted
  url: https://aggors.com/guides
- group: operate
  title: ''
  type: Support
  url: https://aggors.com/support
- group: operate
  title: ''
  type: Contact
  url: https://aggors.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aggors.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aggors.com/terms
- group: commercial
  href: https://artifacts.apis.io/aggors-com/terms/aggors-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aggors-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aggors-com/privacy/aggors-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aggors-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aggors-com/eligibility/aggors-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aggors-com-eligibility.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation page https://aggors.com/merchant-evidence-api provides description but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://aggors.com/merchant-evidence-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Aggors is an individual‑operated company building tools that let people and software inspect observable merchant evidence. It provides a merchant evidence API, guides, methodology, and support, emphasizing transparency of sources, measurements, and policy decisions. The service is not a marketplace, credit bureau, or safety certification.
image: https://aggors.com/assets/social-card.png
layout: provider
modified: '2026-11-01'
name: Aggors
nav: Providers
network: true
overview: 'Aggors is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Merchant Evidence, Transparency, and Tools.


  Aggors'' developer surface includes documentation, API reference, getting-started guide, support, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.72
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aggors-com/aggors-com-2026-12-08T091912.png
security:
- kind: domain-security
  name: Aggors Domain Security
  slug: aggors-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aggors-com
tags:
- Company
- Merchant Evidence
- Transparency
- Tools
website: https://aggors.com/
---
