---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Tidy Byte Tools Agentic Access
  operation_count: 2
  slug: tidybytetools-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Small, fast text and data tools API.
  name: Tidy Byte Tools API
  slug: tidy-byte-tools-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/tidybytetools/agentic-access/tidybytetools-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tidybytetools-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tidybytetools/rules/tidybytetools-rules.yml
  title: ''
  type: Spectral
  url: rules/tidybytetools-rules.yml
- group: agent
  href: https://artifacts.apis.io/tidybytetools/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tidybytetools/errors/tidybytetools-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tidybytetools-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tidybytetools/conformance/tidybytetools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tidybytetools-conformance.yml
- group: other
  href: https://artifacts.apis.io/tidybytetools/hosts/tidybytetools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tidybytetools-hosts.yml
- group: other
  href: https://artifacts.apis.io/tidybytetools/vendors/tidybytetools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tidybytetools-vendors.yml
- group: build
  href: https://artifacts.apis.io/tidybytetools/packages/tidybytetools-packages.yml
  title: ''
  type: SDKs
  url: packages/tidybytetools-packages.yml
- group: build
  href: https://artifacts.apis.io/tidybytetools/packages/tidybytetools-packages.yml
  title: ''
  type: Packages
  url: packages/tidybytetools-packages.yml
- group: auth
  href: https://artifacts.apis.io/tidybytetools/security/tidybytetools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tidybytetools-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tidybytetools/authentication/tidybytetools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tidybytetools-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://tidybytetools.tidybytetools.workers.dev
- group: docs
  title: ''
  type: Documentation
  url: https://tidybytetools.tidybytetools.workers.dev/apis.json
- group: commercial
  title: ''
  type: Pricing
  url: https://tidybytetools.tidybytetools.workers.dev/pricing
- group: docs
  title: ''
  type: OpenAPI
  url: https://tidybytetools.tidybytetools.workers.dev/openapi.json
created: '2026-11-18'
description: Tidy Byte Tools provides a suite of small, pure‑compute HTTP endpoints that clean and transform messy data. The API offers utilities such as JSON repair, Base64 encoding/decoding, text hashing, Markdown chunking, YAML↔JSON conversion, XML↔JSON conversion, HTML sanitisation, date‑time parsing, UUID/ULID generation, JWT decoding, cron parsing, barcode checksum validation, SQL formatting, and unit conversion. All endpoints are free to try with generous rate limits and no required authentication for basic use, making it ideal for developers and AI agents needing quick data manipulation at the edge.
layout: provider
modified: '2026-11-18'
name: Tidy Byte Tools
nav: Providers
network: true
overview: 'Tidy Byte Tools is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Transformation, Utilities, Free, and Edge Computing.


  The Tidy Byte Tools catalog on APIs.io includes 1 Spectral governance ruleset.


  Tidy Byte Tools'' developer surface includes authentication, documentation, pricing, and 12 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Tidy Byte Tools API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: tidybytetools-rules
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 13.2
      score: 9.0
      weight: 0.15
    base: 15.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.69
  coverage:
    artifact_dirs: 13
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.4
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tidy Byte Tools Authentication
  slug: tidybytetools-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Tidy Byte Tools Domain Security
  slug: tidybytetools-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: tidybytetools-create-key-and-probe-auth
  slug: tidybytetools-create-key-and-probe-auth
slug: tidybytetools
tags:
- Data Transformation
- Utilities
- Free
- Edge Computing
website: https://tidybytetools.tidybytetools.workers.dev
---
