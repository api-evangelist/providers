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
  href: https://artifacts.apis.io/xcelsa-labs/hosts/xcelsa-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xcelsa-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/xcelsa-labs/integrations/xcelsa-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/xcelsa-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/xcelsa-labs/vendors/xcelsa-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xcelsa-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xcelsa-labs/security/xcelsa-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xcelsa-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xcelsa.ai/
- group: other
  title: ''
  type: Leadership
  url: https://xcelsa.ai/team/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xcelsa-labs
- group: company
  title: ''
  type: Careers
  url: https://xcelsa.ai/careers/
coverage:
  checked: '2026-12-24'
  detail: xcelsa.ai is a five-page Next.js marketing site for the Apex chip-design optimization platform (offered via info@xcelsa.ai) with no docs, API reference, llms.txt or contract, and api.xcelsa.ai/docs.xcelsa.ai do not resolve.
  evidence:
  - status: 200
    url: https://xcelsa.ai/
  - status: 200
    url: https://xcelsa.ai/technology/
  - status: 404
    url: https://xcelsa.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Xcelsa Labs (Xcelsa Labs Inc.) is a New York and San Francisco Bay Area startup founded by three NYU professors that builds "Verified Compute Intelligence" for chip design. Its product, Apex, is an AI design-optimization platform that optimizes RTL for power, performance and area while formally verifying equivalence with the reference design, pairing a verified intelligence stack (fast equivalence checking) with a physical intelligence stack (world models for silicon that reduce EDA tool runs). The team also releases open-source research such as Lea, VeriThoughts, ABC-RL and Masala-CHAI. Xcelsa publishes no public developer API; Apex is offered through direct contact.
layout: provider
modified: '2026-12-24'
name: Xcelsa Labs
nav: Providers
network: true
overview: Xcelsa Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Semiconductors, Chip Design, and EDA.
random_paper: 23
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 5.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.46
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xcelsa Labs Domain Security
  slug: xcelsa-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: xcelsa-labs
tags:
- Company
- Artificial Intelligence
- Semiconductors
- Chip Design
- EDA
- Formal Verification
- Hardware Optimization
website: https://xcelsa.ai/
---
