---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: odilelabs-com Agentic Access
  operation_count: 4
  slug: odilelabs-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.odilelabs.com/v1
  baseurl_source: declared
  description: The Account API from odilelabs-com — 1 operation(s) for account.
  name: odilelabs-com Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account and its lines
    question: Which phone lines does my account have?
  phrasing_ops: 1
  slug: odilelabs-com-account-api
- baseURL: https://api.odilelabs.com/v1
  baseurl_source: declared
  description: The Lines API from odilelabs-com — 2 operation(s) for lines.
  name: odilelabs-com Lines API
  phrasing_intents:
  - id: listLines
    intent: List my answering lines
    question: Which answering lines do I have set up?
  - id: setUpLine
    intent: Set up an answering line
    question: How do I get an answering line for my US business?
  - id: getLine
    intent: Get an answering line's status and number
    question: Is my answering line live yet?
  phrasing_ops: 3
  slug: odilelabs-com-lines-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/odilelabs-com/capabilities/odilelabs-com-capability-edges.yml
  title: odilelabs-com Business Capability Map
  type: CapabilityMap
  url: capabilities/odilelabs-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/odilelabs-com/vocabulary/odilelabs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/odilelabs-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/odilelabs-com/data-model/odilelabs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/odilelabs-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/odilelabs-com/agentic-access/odilelabs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/odilelabs-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/odilelabs-com/plans/odilelabs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/odilelabs-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/odilelabs-com/rules/odilelabs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/odilelabs-com-rules.yml
- group: auth
  title: ''
  type: Compliance
  url: https://odilelabs.com/security
- group: design
  href: https://artifacts.apis.io/odilelabs-com/errors/odilelabs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/odilelabs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/odilelabs-com/conformance/odilelabs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/odilelabs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/odilelabs-com/llms/odilelabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/odilelabs-com-llms.txt
- group: other
  href: https://artifacts.apis.io/odilelabs-com/a2a/odilelabs-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/odilelabs-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/odilelabs-com/well-known/odilelabs-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/odilelabs-com-security.txt
- group: agent
  href: https://artifacts.apis.io/odilelabs-com/well-known/odilelabs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/odilelabs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/odilelabs-com/hosts/odilelabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/odilelabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/odilelabs-com/vendors/odilelabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/odilelabs-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://odilelabs.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://odilelabs.com/signup
- group: auth
  title: ''
  type: Security
  url: https://odilelabs.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://odilelabs.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://odilelabs.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://odilelabs.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://gate.odilelabs.com/guides/openshell-gate
- group: operate
  title: ''
  type: ChangeLog
  url: https://odilelabs.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://odilelabs.com/developers
- group: auth
  href: https://artifacts.apis.io/odilelabs-com/security/odilelabs-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/odilelabs-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/odilelabs-com/security/odilelabs-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/odilelabs-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/odilelabs-com/security/odilelabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odilelabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://odilelabs.com/
- group: commercial
  href: https://artifacts.apis.io/odilelabs-com/terms/odilelabs-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/odilelabs-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/odilelabs-com/privacy/odilelabs-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/odilelabs-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/odilelabs-com/eligibility/odilelabs-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/odilelabs-com-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://odilelabs.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Odile Labs provides communication infrastructure that connects people, businesses, and AI agents. It offers AI‑powered call answering and texting services, a one‑page website product, and developer tools such as an API gateway and phone‑number provisioning for AI agents. The solutions target businesses that miss calls, developers building AI agents, and agencies needing automated reception.
finops:
- has_sources: true
  method: derived
  name: odilelabs-com Finops
  primary_unit: seat
  service_category: ''
  slug: odilelabs-com-finops
  template: false
image: https://odilelabs.com/media/labs-og.png
json_schemas:
- name: LineSetupResult
  property_count: 0
  slug: odilelabs-com-line-setup-result
- name: LineSetup
  property_count: 0
  slug: odilelabs-com-line-setup
layout: provider
modified: '2026-10-30'
name: odilelabs-com
nav: Providers
network: true
overview: 'odilelabs-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Account API and Lines API. Tagged areas include Communication Infrastructure, AI Receptionist, Phone Answering, and Developer API.


  The odilelabs-com catalog on APIs.io includes 1 Spectral governance ruleset.


  odilelabs-com''s developer surface includes signup flow, pricing, documentation, changelog, API reference, and 27 more developer resources.'
plans:
- name: odilelabs-com Plans Pricing
  plan_count: 8
  slug: odilelabs-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: odilelabs-com API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: odilelabs-com-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.6
  coverage:
    artifact_dirs: 30
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 22.6
    discoverability: 76.8
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/odilelabs-com/odilelabs-com-2026-11-03T140445.png
security:
- kind: domain-security
  name: odilelabs-com Domain Security
  slug: odilelabs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: odilelabs-com Vulnerability Disclosure
  slug: odilelabs-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: odilelabs-com Trust Center
  slug: odilelabs-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: odilelabs-com
tags:
- Communication Infrastructure
- AI Receptionist
- Phone Answering
- Developer API
website: https://odilelabs.com/
---
