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
    agent_skills: documented
    agentic_access: derived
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Foundaree Agentic Access
  operation_count: 1
  slug: foundaree-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public API for searching and matching people on Foundaree.
  name: Foundaree API
  slug: foundaree-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/foundaree-com/agentic-access/foundaree-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/foundaree-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/foundaree-com/rules/foundaree-com-rules.yml
  title: ''
  type: Spectral
  url: rules/foundaree-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/foundaree-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/foundaree-com/conformance/foundaree-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foundaree-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foundaree-com/llms/foundaree-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foundaree-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/foundaree-com/well-known/foundaree-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/foundaree-com-security.txt
- group: agent
  href: https://artifacts.apis.io/foundaree-com/well-known/foundaree-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foundaree-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/foundaree-com/hosts/foundaree-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foundaree-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/foundaree-com/vendors/foundaree-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foundaree-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foundaree.com/terms
- group: auth
  title: ''
  type: Security
  url: https://foundaree.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foundaree.com/privacy
- group: start
  title: ''
  type: Login
  url: https://foundaree.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://foundaree.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/foundaree-com/security/foundaree-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/foundaree-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/foundaree-com/security/foundaree-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foundaree-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foundaree.com/
created: '2026-11-08'
description: Foundaree is a free directory of real people, connecting developers, doctors, designers, electricians, drivers, nurses and co‑founders with those who need their services. Users can search by work, city and availability, and even book appointments via AI assistants like ChatGPT or Claude. The platform offers a searchable profile for each professional, enabling AI‑driven discovery and direct booking, all for free.
image: https://foundaree.com/opengraph-image?c44c08028685a060
layout: provider
modified: '2026-11-08'
name: Foundaree
nav: Providers
network: true
overview: 'Foundaree is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Directory, Artificial Intelligence, Marketplace, Services, and People.


  The Foundaree catalog on APIs.io includes 1 Spectral governance ruleset.


  Foundaree''s developer surface includes API reference and 16 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Foundaree API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: foundaree-com-rules
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 19.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.29
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 8.7
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foundaree-com/foundaree-com-2026-12-08T210553.png
security:
- kind: domain-security
  name: Foundaree Domain Security
  slug: foundaree-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Foundaree Vulnerability Disclosure
  slug: foundaree-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: search
  slug: foundaree-com-search
  url: https://artifacts.apis.io/foundaree-com/skills/foundaree-com-search.md
slug: foundaree-com
tags:
- Directory
- Artificial Intelligence
- Marketplace
- Services
- People
website: https://foundaree.com/
---
