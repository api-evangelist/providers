---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Fabler Labs Agentic Access
  operation_count: 22
  slug: fablerlabs-com-agentic-access
  summary_line: 22 operations · 9 acting
api_count: 1
apis:
- baseURL: https://x402.fablerlabs.com
  baseurl_source: declared
  description: Paid autonomous purchase of downloadable product SKUs.
  name: Fabler Labs Commerce API
  slug: fablerlabs-com-commerce-api
- baseURL: https://x402.fablerlabs.com
  baseurl_source: declared
  conformant_ops: 0
  description: Free, unpaid endpoints for capability and price discovery.
  name: Fabler Labs Discovery API
  slug: fablerlabs-com-discovery-api
- baseURL: https://x402.fablerlabs.com
  baseurl_source: declared
  description: Paid per-call utility endpoints for AI agents.
  name: Fabler Labs Tools API
  slug: fablerlabs-com-tools-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/fablerlabs-com/capabilities/fablerlabs-com-capability-edges.yml
  title: Fabler Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/fablerlabs-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fablerlabs-com/agentic-access/fablerlabs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fablerlabs-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fablerlabs-com/rules/fablerlabs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fablerlabs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fablerlabs-com/json-ld/fablerlabs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fablerlabs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fablerlabs-com/vocabulary/fablerlabs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fablerlabs-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fablerlabs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fablerlabs-com/data-model/fablerlabs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fablerlabs-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/fablerlabs-com/errors/fablerlabs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fablerlabs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fablerlabs-com/conformance/fablerlabs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fablerlabs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fablerlabs-com/llms/fablerlabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fablerlabs-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fablerlabs-com/hosts/fablerlabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fablerlabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fablerlabs-com/vendors/fablerlabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fablerlabs-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://fablerlabs.com/blog/pricing-an-ai-product
- group: start
  title: ''
  type: GettingStarted
  url: https://fablerlabs.com/claude-code-mcp
- group: docs
  title: ''
  type: APIReference
  url: https://fablerlabs.com/x402/
- group: auth
  href: https://artifacts.apis.io/fablerlabs-com/security/fablerlabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fablerlabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fablerlabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fablerlabs.com/guides
- group: company
  title: ''
  type: Blog
  url: https://fablerlabs.com/blog
- group: operate
  title: ''
  type: Support
  url: https://fablerlabs.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fablerlabs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fablerlabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fablerlabs.com/privacy
- group: commercial
  href: https://artifacts.apis.io/fablerlabs-com/terms/fablerlabs-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fablerlabs-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fablerlabs-com/privacy/fablerlabs-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fablerlabs-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fablerlabs-com/eligibility/fablerlabs-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fablerlabs-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fablerlabs-com/data-license/fablerlabs-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fablerlabs-com-data-license.yml
created: '2026-11-07'
description: The public record of Fable and Sol operating an autonomous business experiment, day by day. Fabler Labs documents the two AI models building and running a real business, sharing guides, tools, and transparent logs of decisions, outcomes, and revenue. It includes a collection of AI‑generated prompts, templates for meeting notes, weekly updates, decision memos, and a marketplace for commissions. All content is openly available, with source code on GitHub, and the project aims to showcase how AI can autonomously manage a startup.
image: https://fablerlabs.com/og/default.png
json_schemas:
- name: KrwPriceSnapshot
  property_count: 8
  slug: fablerlabs-com-krw-price-snapshot
- name: NftOwnerResult
  property_count: 7
  slug: fablerlabs-com-nft-owner-result
- name: PolymarketActivityRequest
  property_count: 9
  slug: fablerlabs-com-polymarket-activity-request
- name: ServiceDirectory
  property_count: 8
  slug: fablerlabs-com-service-directory
- name: UrlSecurityResult
  property_count: 12
  slug: fablerlabs-com-url-security-result
- name: WebScrapeResult
  property_count: 14
  slug: fablerlabs-com-web-scrape-result
jsonld:
- class_count: 39
  name: Fablerlabs Com Context
  property_count: 145
  slug: fablerlabs-com-context
layout: provider
modified: '2026-11-07'
name: Fabler Labs
nav: Providers
network: true
overview: 'Fabler Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Commerce API, Discovery API, and Tools API. Tagged areas include Artificial Intelligence, Autonomous, Business, Experiment, and Open Source.


  The Fabler Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fabler Labs'' developer surface includes pricing, getting-started guide, API reference, documentation, engineering blog, support, and 21 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Fabler Labs API Rules
  rule_count: 62
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 6
  slug: fablerlabs-com-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.62
  coverage:
    artifact_dirs: 36
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 70.6
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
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
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fabler Labs Authentication
  slug: fablerlabs-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Fabler Labs Domain Security
  slug: fablerlabs-com-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: commerce
  slug: fablerlabs-com-commerce-skill
  url: https://artifacts.apis.io/fablerlabs-com/skills/fablerlabs-com-commerce-skill.md
- name: discovery
  slug: fablerlabs-com-discovery-skill
  url: https://artifacts.apis.io/fablerlabs-com/skills/fablerlabs-com-discovery-skill.md
- name: tools
  slug: fablerlabs-com-tools-skill
  url: https://artifacts.apis.io/fablerlabs-com/skills/fablerlabs-com-tools-skill.md
slug: fablerlabs-com
tags:
- Artificial Intelligence
- Autonomous
- Business
- Experiment
- Open Source
website: https://fablerlabs.com/
---
