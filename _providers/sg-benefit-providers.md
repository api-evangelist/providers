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
- group: other
  href: https://artifacts.apis.io/sg-benefit-providers/hosts/sg-benefit-providers-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sg-benefit-providers-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sgbenefitproviders.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://sgbenefitproviders.com/leadership/
- group: auth
  href: https://artifacts.apis.io/sg-benefit-providers/security/sg-benefit-providers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sg-benefit-providers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sgbenefitproviders.com/
coverage:
  checked: '2026-12-21'
  detail: The public website provides HTML docs but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://sgbenefitproviders.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: SG Benefit Providers is a Singapore‑based company that offers Medicare benefits and insurance solutions, helping individuals and businesses navigate healthcare coverage options. The firm provides a platform for comparing plans, managing enrollments, and accessing claim information, aiming to simplify the complexities of medical insurance in the region. Their services include benefit administration, eligibility verification, and integration with healthcare providers to streamline the user experience.
layout: provider
modified: '2026-12-21'
name: SG Benefit Providers
nav: Providers
network: true
overview: SG Benefit Providers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Healthcare, Singapore, and Benefits.
random_paper: 31
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 16.6
      score: 4.3
      weight: 0.15
    base: 6.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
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
    regime: Insurance
    regime_id: insurance
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SG Benefit Providers Domain Security
  slug: sg-benefit-providers-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sg-benefit-providers
tags:
- Company
- Insurance
- Healthcare
- Singapore
- Benefits
website: https://sgbenefitproviders.com/
---
