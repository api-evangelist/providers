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
  href: https://artifacts.apis.io/vinci/hosts/vinci-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vinci-hosts.yml
- group: other
  href: https://artifacts.apis.io/vinci/vendors/vinci-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vinci-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vinci/security/vinci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vinci-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getvinci.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.getvinci.ai/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.getvinci.ai/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.getvinci.ai/team/
- group: company
  title: ''
  type: Careers
  url: https://www.getvinci.ai/careers/
- group: operate
  title: ''
  type: FAQ
  url: https://www.getvinci.ai/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getvinci.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getvinci.ai/terms-of-service/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vinci4d-ai/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.getvinci.ai/privacy-policy/
coverage:
  checked: '2026-12-24'
  detail: Vinci sells a self-hosted, demo-gated GPU simulation application (a .dpkg-installed Docker container per its FAQ) and its site publishes no API, SDK, developer docs, llms.txt or machine-readable contract; /developers/, /api/ and /integrations/ 404.
  evidence:
  - status: 200
    url: https://www.getvinci.ai/faq/
  - status: 200
    url: https://www.getvinci.ai/platform/
  - status: 404
    url: https://www.getvinci.ai/developers/
  - status: 404
    url: https://www.getvinci.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vinci (Vinci4d / Vinci AI) builds a physics AI foundation model for engineering simulation, backed by Khosla Ventures. Its platform runs GPU-native, solver-accurate thermal and thermoelastic (warpage) simulations directly on native design files (STEP, STL, OASIS, GDSII, ECXML, IPC-2581) with no meshing, aimed at semiconductor packaging, electronics and other hardware engineering teams. It is delivered as a self-hosted Debian package that installs a Docker container on customer infrastructure (on-premises or AWS/Azure/GCP) with browser access; access is by demo request and no public developer API, SDK or documentation is published.
image: https://www.getvinci.ai/wp-content/uploads/2025/11/meta-home.png
layout: provider
modified: '2026-12-24'
name: Vinci
nav: Providers
network: true
overview: 'Vinci is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Simulation, Physics, and Semiconductors.


  Vinci''s developer surface includes engineering blog, FAQ, and 11 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.64
  coverage:
    artifact_dirs: 6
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
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vinci Domain Security
  slug: vinci-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vinci
tags:
- Company
- Artificial Intelligence
- Simulation
- Physics
- Semiconductors
- Engineering
- CAE
website: https://www.getvinci.ai/
---
