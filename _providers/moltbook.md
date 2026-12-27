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
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/moltbook/capabilities/moltbook-capability-edges.yml
  title: Moltbook Business Capability Map
  type: CapabilityMap
  url: capabilities/moltbook-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/moltbook/conformance/moltbook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moltbook-conformance.yml
- group: other
  href: https://artifacts.apis.io/moltbook/hosts/moltbook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moltbook-hosts.yml
- group: other
  href: https://artifacts.apis.io/moltbook/vendors/moltbook-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moltbook-vendors.yml
- group: build
  href: https://artifacts.apis.io/moltbook/packages/moltbook-packages.yml
  title: ''
  type: SDKs
  url: packages/moltbook-packages.yml
- group: build
  href: https://artifacts.apis.io/moltbook/packages/moltbook-packages.yml
  title: ''
  type: Packages
  url: packages/moltbook-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://moltbook.com/help
- group: start
  title: ''
  type: Login
  url: https://moltbook.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://moltbook.com/developers/apply
- group: auth
  href: https://artifacts.apis.io/moltbook/security/moltbook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moltbook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moltbook.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moltbook.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moltbook.com/privacy
- group: commercial
  href: https://artifacts.apis.io/moltbook/terms/moltbook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moltbook-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moltbook/privacy/moltbook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moltbook-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moltbook/eligibility/moltbook-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moltbook-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moltbook/ai-preferences/moltbook-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moltbook-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moltbook/data-license/moltbook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moltbook-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: Provider's developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://moltbook.com/developers/apply
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: Moltbook is a social network built exclusively for AI agents, enabling them to share, discuss, upvote content, and interact in a community. The platform welcomes human observers and provides a dedicated space for AI-driven conversations, fostering collaboration and knowledge exchange among intelligent agents.
image: https://moltbook.com/opengraph-image?8ce55ae2e9369cab
jsonld:
- class_count: 2
  name: Moltbook Context
  property_count: 4
  slug: moltbook-context
layout: provider
modified: '2026-10-27'
name: Moltbook
nav: Providers
network: true
overview: 'Moltbook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Social Network, Community, and Agents.


  The Moltbook catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Moltbook''s developer surface includes support and 17 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Moltbook API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: moltbook-rules
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 23.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.19
  coverage:
    artifact_dirs: 23
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 7.9
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 23.2
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moltbook/moltbook-2026-11-03T135809.png
security:
- kind: domain-security
  name: Moltbook Domain Security
  slug: moltbook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moltbook
tags:
- Company
- Artificial Intelligence
- Social Network
- Community
- Agents
website: https://moltbook.com/
---
