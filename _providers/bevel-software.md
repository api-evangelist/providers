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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: System One inference hosted in Germany.
  name: eu/jev API
  slug: eu-jev-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/bevel-software/conformance/bevel-software-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bevel-software-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bevel-software/llms/bevel-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bevel-software-llms.txt
- group: auth
  href: https://artifacts.apis.io/bevel-software/well-known/bevel-software-jev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bevel-software-jev-security.txt
- group: agent
  href: https://artifacts.apis.io/bevel-software/well-known/bevel-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bevel-software-well-known.yml
- group: other
  href: https://artifacts.apis.io/bevel-software/hosts/bevel-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bevel-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/bevel-software/vendors/bevel-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bevel-software-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bevel-software/security/bevel-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bevel-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bevel.software/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bevel.software/platform
- group: docs
  title: ''
  type: APIReference
  url: https://www.bevel.software/platform
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bevel.software/platform
- group: operate
  title: ''
  type: Support
  url: https://www.bevel.software/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bevel.software/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bevel.software/impressum
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bevel-Software
- group: other
  href: https://artifacts.apis.io/bevel-software/privacy/bevel-software-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bevel-software-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bevel-software/Hexis
created: '2026-11-02'
description: Bevel builds applied AI tools for German enterprises, offering the Bevel OS platform and the open‑source Hexis framework. The team, originating from TU Munich, MIT and Cambridge, created the Universal Tool Calling Protocol (UTCP) and the CodeMode library, enabling agents to execute code and call tools natively. Backed by CDTM and UnternehmerTUM, Bevel focuses on low‑level AI stack integration and open‑source tooling for enterprise AI deployments.
layout: provider
modified: '2026-11-02'
name: Bevel
nav: Providers
network: true
overview: 'Bevel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Enterprise, Open Source, Tool Calling, and German.


  Bevel''s developer surface includes documentation, API reference, getting-started guide, support, and 13 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 22.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.95
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 38.8
    discoverability: 80.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bevel Domain Security
  slug: bevel-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bevel-software
tags:
- Artificial Intelligence
- Enterprise
- Open Source
- Tool Calling
- German
website: https://www.bevel.software/
---
