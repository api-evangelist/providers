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
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: GroundTruths Agentic Access
  operation_count: 6
  slug: groundtruths-xyz-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- description: Provides prediction‑market data and analytics via the GroundTruths platform.
  name: GroundTruths API
  slug: groundtruths-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/groundtruths-xyz/agentic-access/groundtruths-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/groundtruths-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/groundtruths-xyz/rules/groundtruths-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/groundtruths-xyz-rules.yml
- group: auth
  href: https://artifacts.apis.io/groundtruths-xyz/security/groundtruths-xyz-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/groundtruths-xyz-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/groundtruths-xyz/errors/groundtruths-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/groundtruths-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/groundtruths-xyz/conformance/groundtruths-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groundtruths-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/groundtruths-xyz/llms/groundtruths-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groundtruths-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/groundtruths-xyz/a2a/groundtruths-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/groundtruths-xyz-a2a.yml
- group: auth
  href: https://artifacts.apis.io/groundtruths-xyz/well-known/groundtruths-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/groundtruths-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/groundtruths-xyz/well-known/groundtruths-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groundtruths-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/groundtruths-xyz/hosts/groundtruths-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groundtruths-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/groundtruths-xyz/vendors/groundtruths-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/groundtruths-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/groundtruths-xyz/authentication/groundtruths-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groundtruths-xyz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/groundtruths-xyz/security/groundtruths-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/groundtruths-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/groundtruths-xyz/security/groundtruths-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groundtruths-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://groundtruths.xyz/
- group: start
  title: ''
  type: GettingStarted
  url: https://groundtruths.xyz/linecheck
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://groundtruths.xyz/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://groundtruths.xyz/.well-known/skills/index.json
created: '2026-11-10'
description: GroundTruths provides a prediction‑market platform that records betting activity on various outcomes. The live board (LINE CHECK) shows who is buying tonight’s lines, with counts and sample sizes. The service offers transparent market data, wallet records, and analytics for participants to track and analyze betting trends across diverse markets.
image: https://groundtruths.xyz/gtruth/coin.png
layout: provider
modified: '2026-11-10'
name: GroundTruths
nav: Providers
network: true
overview: 'GroundTruths is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Prediction-Market, Betting, Analytics, and Finance.


  The GroundTruths catalog on APIs.io includes 1 Spectral governance ruleset.


  GroundTruths'' developer surface includes authentication, getting-started guide, and 16 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: GroundTruths API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: groundtruths-xyz-rules
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 16.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.81
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.7
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/groundtruths-xyz/groundtruths-xyz-2026-12-08T213417.png
security:
- kind: authentication
  name: GroundTruths Authentication
  slug: groundtruths-xyz-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: GroundTruths Domain Security
  slug: groundtruths-xyz-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: GroundTruths Vulnerability Disclosure
  slug: groundtruths-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: groundtruths-xyz
tags:
- Company
- Prediction-Market
- Betting
- Analytics
- Finance
website: https://groundtruths.xyz/
---
