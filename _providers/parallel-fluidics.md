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
- description: Microfluidic automation platform API (documentation available at the Design Guide).
  name: Parallel Fluidics API
  slug: parallel-fluidics-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/parallel-fluidics/hosts/parallel-fluidics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parallel-fluidics-hosts.yml
- group: other
  href: https://artifacts.apis.io/parallel-fluidics/vendors/parallel-fluidics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parallel-fluidics-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parallelfluidics.com/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.parallelfluidics.com/account/sign-in
- group: auth
  href: https://artifacts.apis.io/parallel-fluidics/security/parallel-fluidics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parallel-fluidics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.parallelfluidics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.parallelfluidics.com/resources/design-guide
coverage:
  checked: '2026-12-18'
  detail: The provider's documentation site is a JavaScript‑rendered SPA, preventing automated retrieval of a machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.parallelfluidics.com/resources/design-guide
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: Parallel Fluidics provides microfluidic automation solutions for life science laboratories, offering hardware platforms such as FPUs and LNP Screening Arrays to accelerate drug discovery and disease research. Their cloud‑enabled software orchestrates liquid handling workflows without the need for traditional robotic systems, enabling rapid prototyping and scaling of microfluidic devices. The company aims to democratize advanced lab automation for scientific teams.
image: https://a-us.storyblok.com/f/1023207/2400x1260/3220329419/og-home.png
layout: provider
modified: '2026-12-18'
name: Parallel Fluidics
nav: Providers
network: true
overview: 'Parallel Fluidics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Microfluidics, Lab Automation, Biotechnology, and Life Sciences.


  Parallel Fluidics'' developer surface includes documentation and 6 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 11.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parallel Fluidics Domain Security
  slug: parallel-fluidics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: parallel-fluidics
tags:
- Company
- Microfluidics
- Lab Automation
- Biotechnology
- Life Sciences
website: https://www.parallelfluidics.com/
---
