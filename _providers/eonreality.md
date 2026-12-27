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
- group: agent
  href: https://artifacts.apis.io/eonreality/llms/eonreality-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eonreality-llms.txt
- group: other
  href: https://artifacts.apis.io/eonreality/hosts/eonreality-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eonreality-hosts.yml
- group: other
  href: https://artifacts.apis.io/eonreality/vendors/eonreality-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eonreality-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eonreality.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eonreality.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/eonreality/security/eonreality-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eonreality-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eonreality.com
coverage:
  checked: '2026-12-01'
  detail: EON Reality provides XR solutions but does not expose a public developer API.
  evidence:
  - status: 200
    url: https://eonreality.com
  reason: tenant-only
  state: none
created: '2026-12-01'
description: EON Reality is a global leader in augmented and virtual reality solutions, providing AI‑assisted XR‑based knowledge transfer for education and industry. Their platform enables immersive training, simulations, and interactive learning experiences across sectors such as academia, government, and enterprise, leveraging products like EON Universal, EON XR Infinite, and EON Live to create realistic, data‑driven environments.
image: https://eonreality.com/wp-content/uploads/2024/02/EON-Reality-Advances-Expansion-in-the-Bahamas-with-10000-Customized-Courses-Launches-First-Spatial-AI-Center-and-Introduces-EON-AI-Autonomous-Agents.jpg
layout: provider
modified: '2026-12-01'
name: EON Reality
nav: Providers
network: true
overview: EON Reality is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AR/VR, Education, Enterprise, and Artificial Intelligence.
random_paper: 4
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 18.4
      score: 9.0
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.53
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EON Reality Domain Security
  slug: eonreality-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eonreality
tags:
- Company
- AR/VR
- Education
- Enterprise
- Artificial Intelligence
website: https://eonreality.com
---
