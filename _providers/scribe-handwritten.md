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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Scribe Handwritten Agentic Access
  operation_count: 23
  slug: scribe-handwritten-agentic-access
  summary_line: 23 operations · 14 acting
api_count: 1
apis:
- description: v0 Endpoints
  name: Scribe Handwritten v0 Endpoints API
  phrasing_intents:
  - id: b3fda5926098bbcaa12f5bdfca71bfd5
    intent: List handwritten campaigns
    question: Which handwritten campaigns have I created?
  - id: 8c098f0fe474498c369c89d2ead7efb8
    intent: Create a blank campaign draft
    question: How do I start a new blank campaign draft?
  - id: c9d5b3ea7b270609508f918abc5b1212
    intent: Create a handwritten campaign
    question: How do I create a handwritten campaign from my Canva designs?
  - id: 95a5e238a93b24fcc401864962c1beee
    intent: Edit an existing handwritten campaign
    question: Can I edit a draft campaign I already started?
  - id: ce7c7b9bdb1f8f7e0d06dad6a3c63e39
    intent: Get a handwritten campaign's details
    question: What are the details of one handwritten campaign?
  - id: 04fc6b2ab6ce7d60ea5134ae7cda72ce
    intent: Create a sub-account
    question: How do I create a new sub-account under my user?
  - id: f4c9938b787c7975f70d7381602b125d
    intent: Delete a handwritten campaign
    question: How do I delete a handwritten campaign?
  - id: da9e42f728c2ce5ae97a973d0d1fc8e5
    intent: Add contacts to a handwritten campaign
    question: How do I bulk add contacts to a handwritten campaign?
  phrasing_ops: 9
  slug: scribe-handwritten-v0-endpoints-api
- description: v1 Endpoints
  name: Scribe Handwritten v1 Endpoints API
  phrasing_intents:
  - id: 586b27b86ad52275152b7639d6c00e39
    intent: Refresh an expired access token
    question: How do I get a new API access token after the old one expired?
  - id: cda2170c74febfe97915933d66a1be5f
    intent: Get a campaign's details
    question: What are the details of a specific campaign?
  - id: edbb404c86cf130a91866866437d0970
    intent: Add contacts to a campaign in bulk
    question: How do I add many contacts to a campaign at once?
  - id: 609c0897cf8e8f8778bd2f1d49753e4d
    intent: Rename a campaign
    question: Can I rename a top-level campaign?
  - id: 2c0e3d12b873103a5489bd16906d1ae0
    intent: Submit a campaign order
    question: How do I submit a campaign order for processing?
  - id: 9ae414f7b655ebf5720fc865cdd85189
    intent: Pause an on-going campaign
    question: Can I pause an on-going campaign?
  - id: 9c2595300957d49f028ed6132b6005d5
    intent: Cancel a pending one-time campaign
    question: How do I cancel a pending one-time campaign?
  - id: aeeb0a513d8fbec0762a9f505179c8f0
    intent: Get a campaign's status
    question: What is the status of a specific campaign order?
  phrasing_ops: 13
  slug: scribe-handwritten-v1-endpoints-api
- description: Wallet
  name: Scribe Handwritten Wallet API
  phrasing_intents:
  - id: getWalletBalance
    intent: Get my wallet balance
    question: How much money is in my wallet right now?
  phrasing_ops: 1
  slug: scribe-handwritten-wallet-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/scribe-handwritten/agentic-access/scribe-handwritten-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scribe-handwritten-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scribe-handwritten/rules/scribe-handwritten-rules.yml
  title: ''
  type: Spectral
  url: rules/scribe-handwritten-rules.yml
- group: design
  href: https://artifacts.apis.io/scribe-handwritten/json-ld/scribe-handwritten-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scribe-handwritten-context.jsonld
- group: design
  href: https://artifacts.apis.io/scribe-handwritten/vocabulary/scribe-handwritten-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scribe-handwritten-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scribe-handwritten/data-model/scribe-handwritten-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scribe-handwritten-data-model.yml
- group: design
  href: https://artifacts.apis.io/scribe-handwritten/errors/scribe-handwritten-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scribe-handwritten-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scribe-handwritten/conformance/scribe-handwritten-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scribe-handwritten-conformance.yml
- group: other
  href: https://artifacts.apis.io/scribe-handwritten/overlays/scribe-handwritten-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/scribe-handwritten-overlay.yaml
- group: other
  href: https://artifacts.apis.io/scribe-handwritten/hosts/scribe-handwritten-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scribe-handwritten-hosts.yml
- group: other
  href: https://artifacts.apis.io/scribe-handwritten/vendors/scribe-handwritten-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scribe-handwritten-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.scribenurture.com/login
- group: start
  title: ''
  type: Login
  url: https://scribenurture.com/login
- group: auth
  href: https://artifacts.apis.io/scribe-handwritten/authentication/scribe-handwritten-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scribe-handwritten-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scribe-handwritten/security/scribe-handwritten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scribe-handwritten-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scribenurture.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://scribenurture.com/wallet
- group: start
  title: ''
  type: GettingStarted
  url: https://api.leadconnectorhq.com/widget/booking/EcwpVBrEmTXbGVIF1QcG
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://scribenurture.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Scribe Handwritten provides a platform that digitizes handwritten notes, allowing users to capture, organize, and share their handwritten content securely online. The service offers tools for scanning, transcribing, and managing handwritten documents, catering to professionals, students, and creatives who need to preserve the authenticity of their original writing while benefiting from digital accessibility and collaboration features.
image: https://scribenurture.com/img/logo.svg
json_schemas:
- name: Contact
  property_count: 12
  slug: scribe-handwritten-contact
- name: Order
  property_count: 33
  slug: scribe-handwritten-order
- name: Transaction Resource
  property_count: 9
  slug: scribe-handwritten-transaction-resource
jsonld:
- class_count: 3
  name: Scribe Handwritten Context
  property_count: 48
  slug: scribe-handwritten-context
layout: provider
modified: '2026-10-27'
name: Scribe Handwritten
nav: Providers
network: true
overview: 'Scribe Handwritten publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: v0 Endpoints API, v1 Endpoints API, and Wallet API. Tagged areas include Company, Handwriting, Digital, Collaboration, and Productivity.


  The Scribe Handwritten catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scribe Handwritten''s developer surface includes support, authentication, pricing, getting-started guide, and 13 more developer resources.'
plans:
- name: Scribe Handwritten Plans Pricing
  plan_count: 0
  slug: scribe-handwritten-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Scribe Handwritten Rate Limits
  slug: scribe-handwritten-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Scribe Handwritten API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: scribe-handwritten-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.62
  coverage:
    artifact_dirs: 25
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scribe-handwritten/scribe-handwritten-2026-11-03T142847.png
security:
- kind: authentication
  name: Scribe Handwritten Authentication
  slug: scribe-handwritten-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Scribe Handwritten Domain Security
  slug: scribe-handwritten-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: create-campaign
  slug: scribe-handwritten-create-campaign
  url: https://artifacts.apis.io/scribe-handwritten/skills/scribe-handwritten-create-campaign.md
slug: scribe-handwritten
tags:
- Company
- Handwriting
- Digital
- Collaboration
- Productivity
website: https://scribenurture.com/
---
