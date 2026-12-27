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
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 5.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Vaara provides AI‑driven autonomous agents platform. Documentation is at the How It Works page.
  name: Vaara API
  slug: vaara-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vaara-io/llms/vaara-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vaara-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/vaara-io/well-known/vaara-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vaara-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/vaara-io/hosts/vaara-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vaara-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/vaara-io/vendors/vaara-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vaara-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/vaara-io/packages/vaara-io-packages.yml
  title: ''
  type: SDKs
  url: packages/vaara-io-packages.yml
- group: build
  href: https://artifacts.apis.io/vaara-io/packages/vaara-io-packages.yml
  title: ''
  type: Packages
  url: packages/vaara-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vaara.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vaara.io/privacy
- group: auth
  href: https://artifacts.apis.io/vaara-io/security/vaara-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaara-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vaara.io/
- group: docs
  title: ''
  type: Documentation
  url: https://vaara.io/how-it-works/
coverage:
  checked: '2026-12-25'
  detail: Documentation page https://vaara.io/how-it-works/ contains no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://vaara.io/how-it-works/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Vaara provides AI‑driven autonomous agents designed for enterprise use. Their platform lets organisations define rules that govern every automated action, ensuring compliance, auditability, and transparency. Vaara’s agents can integrate with internal systems, process data, and execute tasks while maintaining a verifiable record of decisions. The service emphasizes security, privacy, and extensibility, offering customizable workflows and robust monitoring for enterprise environments.
image: https://vaara.io/og/en-home.png
layout: provider
modified: '2026-12-24'
name: Vaara
nav: Providers
network: true
overview: 'Vaara is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agents, Enterprise, and Automation.


  Vaara''s developer surface includes documentation and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vaara Domain Security
  slug: vaara-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: vaara-io
tags:
- Company
- Artificial Intelligence
- Agents
- Enterprise
- Automation
- Compliance
website: https://vaara.io/
---
