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
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Etch Agentic Access
  operation_count: 12
  slug: etch-systems-agentic-access
  summary_line: 12 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://etch.systems
  baseurl_source: declared
  description: 'Public verification surface: pinnable public keys, OSS-format manifest, browser chain-integrity endpoint.'
  name: Etch Auditor API
  slug: etch-systems-auditor-api
- baseURL: https://etch.systems
  baseurl_source: declared
  description: Well-known metadata endpoints for aggregators and MCP clients.
  name: Etch Discovery API
  slug: etch-systems-discovery-api
- baseURL: https://etch.systems
  baseurl_source: declared
  description: Zero-signup path to a signed audit chain.
  name: Etch Onboarding API
  slug: etch-systems-onboarding-api
- baseURL: https://etch.systems
  baseurl_source: declared
  description: 'Track B v1.0+v1.1 portable per-agent identity: mint, session, rotate, grant/revoke, delegated write.'
  name: Etch Portable identity API
  slug: etch-systems-portable-identity-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/etch-systems/capabilities/etch-systems-capability-edges.yml
  title: Etch Business Capability Map
  type: CapabilityMap
  url: capabilities/etch-systems-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/etch-systems/agentic-access/etch-systems-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/etch-systems-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/etch-systems/plans/etch-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/etch-systems-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/etch-systems/rules/etch-systems-rules.yml
  title: ''
  type: Spectral
  url: rules/etch-systems-rules.yml
- group: design
  href: https://artifacts.apis.io/etch-systems/vocabulary/etch-systems-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/etch-systems-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://etch.systems/compliance
- group: design
  href: https://artifacts.apis.io/etch-systems/conformance/etch-systems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/etch-systems-conformance.yml
- group: agent
  href: https://artifacts.apis.io/etch-systems/llms/etch-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/etch-systems-llms.txt
- group: auth
  href: https://artifacts.apis.io/etch-systems/well-known/etch-systems-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/etch-systems-security.txt
- group: agent
  href: https://artifacts.apis.io/etch-systems/well-known/etch-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/etch-systems-well-known.yml
- group: other
  href: https://artifacts.apis.io/etch-systems/hosts/etch-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/etch-systems-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://etch.systems/security
- group: auth
  href: https://artifacts.apis.io/etch-systems/security/etch-systems-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/etch-systems-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/etch-systems/security/etch-systems-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/etch-systems-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/etch-systems/security/etch-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/etch-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://etch.systems/
- group: docs
  title: ''
  type: Documentation
  url: https://etch.systems/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://etch.systems/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://etch.systems/pricing
- group: start
  title: ''
  type: SignUp
  url: https://etch.systems/signup
created: '2026-11-07'
description: Etch provides a signed audit chain for AI agent decisions, enabling offline verification of events against pinned public keys. It uses a hybrid Ed25519 + FIPS 205 SLH-DSA-SHA2-128f envelope, Merkle chaining, and anchors epochs on Sigstore Rekor and Bitcoin OpenTimestamps, offering independent evidence without trusting the vendor.
image: https://etch.systems/static/site/og/home.png
layout: provider
modified: '2026-11-07'
name: Etch
nav: Providers
network: true
overview: 'Etch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Auditor API, Discovery API, Onboarding API, and 1 more. Tagged areas include Artificial Intelligence, Security, Auditing, Blockchain, and Open Source.


  The Etch catalog on APIs.io includes 1 Spectral governance ruleset.


  Etch''s developer surface includes documentation, getting-started guide, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Etch Plans Pricing
  plan_count: 3
  slug: etch-systems-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Etch API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: etch-systems-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 15.1
      score: 21.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.18
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 48.3
    developer_ergonomics: 20.9
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Etch Domain Security
  slug: etch-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Etch Vulnerability Disclosure
  slug: etch-systems-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Etch Trust Center
  slug: etch-systems-trust-center
  summary_line: SOC 2, HIPAA
slug: etch-systems
tags:
- Artificial Intelligence
- Security
- Auditing
- Blockchain
- Open Source
- Company
website: https://etch.systems/
---
