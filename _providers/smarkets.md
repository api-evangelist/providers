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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 7.4
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/smarkets/rules/smarkets-rules.yml
  title: ''
  type: Spectral
  url: rules/smarkets-rules.yml
- group: design
  href: https://artifacts.apis.io/smarkets/json-ld/smarkets-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smarkets-context.jsonld
- group: design
  href: https://artifacts.apis.io/smarkets/vocabulary/smarkets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smarkets-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/smarkets/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smarkets/data-model/smarkets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smarkets-data-model.yml
- group: auth
  href: https://artifacts.apis.io/smarkets/security/smarkets-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/smarkets-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/smarkets/errors/smarkets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smarkets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smarkets/conformance/smarkets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smarkets-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smarkets/well-known/smarkets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smarkets-well-known.yml
- group: other
  href: https://artifacts.apis.io/smarkets/hosts/smarkets-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smarkets-hosts.yml
- group: other
  href: https://artifacts.apis.io/smarkets/vendors/smarkets-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/smarkets-vendors.yml
- group: build
  href: https://artifacts.apis.io/smarkets/packages/smarkets-packages.yml
  title: ''
  type: SDKs
  url: packages/smarkets-packages.yml
- group: build
  href: https://artifacts.apis.io/smarkets/packages/smarkets-packages.yml
  title: ''
  type: Packages
  url: packages/smarkets-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.smarkets.com/hc/en-gb
- group: operate
  title: ''
  type: StatusPage
  url: https://status.smarkets.com/
- group: company
  title: ''
  type: Newsroom
  url: https://smarkets.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://smarkets.com/team
- group: docs
  title: ''
  type: APIReference
  url: https://docs.smarkets.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smarkets
- group: auth
  href: https://artifacts.apis.io/smarkets/security/smarkets-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smarkets-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smarkets/security/smarkets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smarkets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smarkets.com
coverage:
  checked: '2026-12-21'
  detail: No public OpenAPI spec found on the API host; attempts to fetch /openapi.json returned 404.
  evidence:
  - status: 404
    url: https://api.smarkets.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Smarkets is a financial technology company operating a regulated exchange for event‑driven prediction markets. It offers a platform where users can trade on outcomes of real‑world events such as elections, sports, and current affairs, and also provides the SBK retail sports trading app built on the same pricing infrastructure. The mission is to build transparent, liquid, and accessible markets, keeping transaction fees low and ensuring fair treatment of participants.
jsonld:
- class_count: 3
  name: Smarkets Context
  property_count: 2
  slug: smarkets-context
layout: provider
modified: '2026-12-21'
name: Smarkets
nav: Providers
network: true
overview: 'Smarkets publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Prediction Markets, Trading, and Sports.


  The Smarkets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Smarkets'' developer surface includes support, API reference, and 20 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Smarkets API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 5
  slug: smarkets-rules
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 20.6
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 17.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.08
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 7.9
    developer_ergonomics: 20.3
    discoverability: 48.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Smarkets Domain Security
  slug: smarkets-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Smarkets Vulnerability Disclosure
  slug: smarkets-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: smarkets-place-and-view-order
  slug: smarkets-place-and-view-order
  url: https://artifacts.apis.io/smarkets/skills/smarkets-place-and-view-order.md
- name: smarkets-session-management
  slug: smarkets-session-management
  url: https://artifacts.apis.io/smarkets/skills/smarkets-session-management.md
slug: smarkets
tags:
- Company
- Fintech
- Prediction Markets
- Trading
- Sports
website: https://smarkets.com
---
