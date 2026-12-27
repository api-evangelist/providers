---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Kindora provides an MCP API for funder data access. The developer portal describes the API but no machine‑readable contract was found.
  name: Kindora API
  slug: api
- baseURL: https://mcp.kindora.co
  baseurl_source: declared
  description: 'Kindora API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Kindora API
  slug: kindora-co-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/kindora-co/plans/kindora-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kindora-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kindora-co/rules/kindora-co-rules.yml
  title: ''
  type: Spectral
  url: rules/kindora-co-rules.yml
- group: design
  href: https://artifacts.apis.io/kindora-co/vocabulary/kindora-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kindora-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kindora-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/kindora-co/security/kindora-co-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kindora-co-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/kindora-co/conformance/kindora-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kindora-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kindora-co/llms/kindora-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kindora-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/kindora-co/well-known/kindora-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kindora-co-security.txt
- group: auth
  href: https://artifacts.apis.io/kindora-co/well-known/kindora-co-kindora-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kindora-co-kindora-security.txt
- group: agent
  href: https://artifacts.apis.io/kindora-co/well-known/kindora-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kindora-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/kindora-co/hosts/kindora-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kindora-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/kindora-co/vendors/kindora-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kindora-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kindora.co/en/terms
- group: operate
  title: ''
  type: Support
  url: https://www.kindora.co/en/resources/help-troubleshooting/contact-support
- group: build
  title: ''
  type: SDKs
  url: https://www.kindora.co/en/grants-for/libraries
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kindora.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kindora.co/en/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kindora.co/en/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.kindora.co/en/resources/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.kindora.co/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kindora.co/en/resources/getting-started
- group: auth
  href: https://artifacts.apis.io/kindora-co/security/kindora-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kindora-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kindora-co/security/kindora-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kindora-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kindora.co/
coverage:
  checked: '2026-11-13'
  detail: Developer portal provides API docs but no OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contract was discoverable.
  evidence:
  - status: 404
    url: https://api.kindora.co/openapi.json
  - status: 404
    url: https://api.kindora.co/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kindora is a public benefit corporation building the trust layer for social sector capital. It provides AI‑driven funder search and grant‑making tools for nonprofits and social enterprises, aggregating 270,000+ funders and 9.5M+ grant records. The platform helps organizations become legible to funders, offers free and paid plans, and supplies data via an MCP API and developer tools.
image: https://www.kindora.co/og/kindora-default-en.png
layout: provider
modified: '2026-11-13'
name: Kindora
nav: Providers
network: true
overview: 'Kindora is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Funding, Artificial Intelligence, Data, and Social Impact.


  The Kindora catalog on APIs.io includes 1 Spectral governance ruleset.


  Kindora''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, and 19 more developer resources.'
plans:
- name: Kindora Plans Pricing
  plan_count: 4
  slug: kindora-co-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Kindora API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: kindora-co-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 36.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.78
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 13.3
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kindora Domain Security
  slug: kindora-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kindora Vulnerability Disclosure
  slug: kindora-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kindora-co
tags:
- Non-Profit
- Funding
- Artificial Intelligence
- Data
- Social Impact
website: https://kindora.co/
---
