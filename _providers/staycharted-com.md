---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: StayCharted Agentic Access
  operation_count: 33
  slug: staycharted-com-agentic-access
  summary_line: 33 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://amt.staycharted.com
  baseurl_source: declared
  description: Add, change, hand over and cancel the customers you manage.
  name: StayCharted Customers API
  slug: staycharted-com-customers-api
- baseURL: https://amt.staycharted.com
  baseurl_source: declared
  description: Build, train, test and publish a customer's models.
  name: StayCharted Models API
  slug: staycharted-com-models-api
- baseURL: https://amt.staycharted.com
  baseurl_source: declared
  description: Who the key belongs to.
  name: StayCharted Partner API
  slug: staycharted-com-partner-api
- baseURL: https://amt.staycharted.com
  baseurl_source: declared
  description: Ask a customer's published model, one record or a batch.
  name: StayCharted Predictions API
  slug: staycharted-com-predictions-api
- baseURL: https://amt.staycharted.com
  baseurl_source: declared
  description: Answers the model was unsure of, for a person to confirm.
  name: StayCharted Review Queue API
  slug: staycharted-com-review-queue-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/staycharted-com/capabilities/staycharted-com-capability-edges.yml
  title: StayCharted Business Capability Map
  type: CapabilityMap
  url: capabilities/staycharted-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/staycharted-com/agentic-access/staycharted-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/staycharted-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/staycharted-com/plans/staycharted-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/staycharted-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/staycharted-com/rules/staycharted-com-rules.yml
  title: ''
  type: Spectral
  url: rules/staycharted-com-rules.yml
- group: design
  href: https://artifacts.apis.io/staycharted-com/json-ld/staycharted-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/staycharted-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/staycharted-com/vocabulary/staycharted-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/staycharted-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/staycharted-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/staycharted-com/data-model/staycharted-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/staycharted-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/staycharted-com/changelog/staycharted-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/staycharted-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/staycharted-com/errors/staycharted-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/staycharted-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/staycharted-com/conformance/staycharted-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/staycharted-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/staycharted-com/llms/staycharted-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/staycharted-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/staycharted-com/well-known/staycharted-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/staycharted-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/staycharted-com/hosts/staycharted-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/staycharted-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/staycharted-com/vendors/staycharted-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/staycharted-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://staycharted.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://staycharted.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://staycharted.com/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://staycharted.com/release-notes
- group: auth
  href: https://artifacts.apis.io/staycharted-com/authentication/staycharted-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/staycharted-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/staycharted-com/security/staycharted-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/staycharted-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/staycharted-com/security/staycharted-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/staycharted-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/staycharted-com/security/staycharted-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/staycharted-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://staycharted.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://staycharted.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://staycharted.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://staycharted.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://staycharted.com/developers
- group: operate
  title: ''
  type: Support
  url: https://staycharted.com/support-ticket-routing
- group: company
  title: ''
  type: Blog
  url: https://staycharted.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://staycharted.com/pricing
created: '2026-11-25'
description: StayCharted provides a platform that lets businesses turn spreadsheets and images into private AI models. Users can train models on their own cloud, integrate via Google Sheets add‑on, API, or Claude/ChatGPT, and apply them to tasks like document classification, image categorization, support ticket routing, and insurance claim triage. The service emphasizes data privacy, offering masking of sensitive information and secure handling of training data.
image: https://staycharted.com/social/home-private-ai.png
json_schemas:
- name: Customer
  property_count: 14
  slug: staycharted-com-customer
- name: ModelDetail
  property_count: 10
  slug: staycharted-com-model-detail
- name: NewCustomer
  property_count: 5
  slug: staycharted-com-new-customer
- name: Quality
  property_count: 9
  slug: staycharted-com-quality
- name: ReviewPage
  property_count: 6
  slug: staycharted-com-review-page
- name: TrainingJob
  property_count: 5
  slug: staycharted-com-training-job
jsonld:
- class_count: 18
  name: Staycharted Com Context
  property_count: 77
  slug: staycharted-com-context
layout: provider
modified: '2026-11-25'
name: StayCharted
nav: Providers
network: true
overview: 'StayCharted publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Customers API, Models API, Partner API, and 2 more. Tagged areas include Artificial Intelligence, Privacy, Machine Learning, Image Processing, and Document Classification.


  The StayCharted catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StayCharted''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 24 more developer resources.'
plans:
- name: StayCharted Plans Pricing
  plan_count: 4
  slug: staycharted-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: StayCharted API Rules
  rule_count: 64
  severity_counts:
    error: 56
    hint: 0
    info: 4
    warn: 4
  slug: staycharted-com-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.52
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StayCharted Authentication
  slug: staycharted-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: StayCharted Domain Security
  slug: staycharted-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: StayCharted Vulnerability Disclosure
  slug: staycharted-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: StayCharted Trust Center
  slug: staycharted-com-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: staycharted-com-add-and-retrieve-customer
  slug: staycharted-com-add-and-retrieve-customer
  url: https://artifacts.apis.io/staycharted-com/skills/staycharted-com-add-and-retrieve-customer.md
- name: staycharted-com-batch-fill
  slug: staycharted-com-batch-fill
  url: https://artifacts.apis.io/staycharted-com/skills/staycharted-com-batch-fill.md
- name: staycharted-com-review-queue
  slug: staycharted-com-review-queue
  url: https://artifacts.apis.io/staycharted-com/skills/staycharted-com-review-queue.md
- name: staycharted-com-train-and-publish-model
  slug: staycharted-com-train-and-publish-model
  url: https://artifacts.apis.io/staycharted-com/skills/staycharted-com-train-and-publish-model.md
slug: staycharted-com
tags:
- Artificial Intelligence
- Privacy
- Machine Learning
- Image Processing
- Document Classification
website: https://staycharted.com/
---
