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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Redeal Agentic Access
  operation_count: 15
  slug: redeal-dev-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.redeal.dev
  baseurl_source: declared
  description: The Certificates API from Redeal — 3 operation(s) for certificates.
  name: Redeal Certificates API
  slug: redeal-dev-certificates-api
- baseURL: https://api.redeal.dev
  baseurl_source: declared
  description: The Deals API from Redeal — 8 operation(s) for deals.
  name: Redeal Deals API
  slug: redeal-dev-deals-api
- baseURL: https://api.redeal.dev
  baseurl_source: declared
  description: The onboarding API from Redeal — 3 operation(s) for onboarding.
  name: Redeal Onboarding API
  slug: redeal-dev-onboarding-api
- baseURL: https://api.redeal.dev
  baseurl_source: declared
  description: The transparency API from Redeal — 1 operation(s) for transparency.
  name: Redeal Transparency API
  slug: redeal-dev-transparency-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/redeal-dev/agentic-access/redeal-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/redeal-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/redeal-dev/rules/redeal-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/redeal-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/redeal-dev/json-ld/redeal-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/redeal-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/redeal-dev/vocabulary/redeal-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/redeal-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/redeal-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/redeal-dev/data-model/redeal-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/redeal-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/redeal-dev/conventions/redeal-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/redeal-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/redeal-dev/conventions/redeal-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/redeal-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/redeal-dev/errors/redeal-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/redeal-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/redeal-dev/conformance/redeal-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redeal-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/redeal-dev/llms/redeal-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redeal-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/redeal-dev/well-known/redeal-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/redeal-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/redeal-dev/well-known/redeal-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/redeal-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/redeal-dev/well-known/redeal-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redeal-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/redeal-dev/hosts/redeal-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redeal-dev-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://redeal.dev/trust
- group: auth
  title: ''
  type: Security
  url: https://redeal.dev/.well-known/security.txt
- group: company
  title: ''
  type: Blog
  url: https://redeal.dev/blog
- group: docs
  title: ''
  type: APIReference
  url: https://redeal.dev/docs/
- group: auth
  href: https://artifacts.apis.io/redeal-dev/authentication/redeal-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redeal-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/redeal-dev/security/redeal-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/redeal-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/redeal-dev/security/redeal-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redeal-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redeal.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://redead.dev/docs
created: '2026-11-22'
description: Redeal provides a fairness-computation API that enables parties to split costs, run sealed-bid auctions, compute Shapley values, and generate verifiable random selections. The service offers free verification of certificates, transparent transparency logs, and open-source algorithms. It aims to facilitate equitable, provably fair deals without requiring user accounts, handling sensitive data securely, and supporting AI agents as participants.
image: https://redeal.dev/og-image.png
json_schemas:
- name: Certificate
  property_count: 16
  slug: redeal-dev-certificate
- name: DealView
  property_count: 17
  slug: redeal-dev-deal-view
jsonld:
- class_count: 2
  name: Redeal Dev Context
  property_count: 26
  slug: redeal-dev-context
layout: provider
modified: '2026-11-22'
name: Redeal
nav: Providers
network: true
overview: 'Redeal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Certificates API, Deals API, Onboarding API, and 1 more. Tagged areas include Fairness Computation, Sealed‑Bid Auction, Shapley Value, and Verification.


  The Redeal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Redeal''s developer surface includes engineering blog, API reference, authentication, documentation, and 20 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Redeal API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 1
  slug: redeal-dev-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.48
  coverage:
    artifact_dirs: 21
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 55.1
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Redeal Authentication
  slug: redeal-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Redeal Domain Security
  slug: redeal-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Redeal Vulnerability Disclosure
  slug: redeal-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: redeal-dev-create-deal-workflow
  slug: redeal-dev-create-deal-workflow
  url: https://artifacts.apis.io/redeal-dev/skills/redeal-dev-create-deal-workflow.md
slug: redeal-dev
tags:
- Fairness Computation
- Sealed‑Bid Auction
- Shapley Value
- Verification
website: https://redeal.dev/
---
