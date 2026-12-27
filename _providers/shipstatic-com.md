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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for ShipStatic static site hosting platform
  name: ShipStatic API
  slug: shipstatic-api
- description: 'ShipStatic API as documented publicly: 26 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: ShipStatic API
  slug: shipstatic-com-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/shipstatic-com/rules/shipstatic-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shipstatic-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shipstatic-com/json-ld/shipstatic-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shipstatic-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/shipstatic-com/vocabulary/shipstatic-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shipstatic-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shipstatic-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shipstatic-com/data-model/shipstatic-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shipstatic-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/shipstatic-com/cli/shipstatic-com-cli.yml
  title: ''
  type: CLI
  url: cli/shipstatic-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/shipstatic-com/security/shipstatic-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/shipstatic-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shipstatic-com/authentication/shipstatic-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipstatic-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/shipstatic-com/conformance/shipstatic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipstatic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shipstatic-com/llms/shipstatic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipstatic-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/shipstatic-com/well-known/shipstatic-com-shipstatic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shipstatic-com-shipstatic-security.txt
- group: auth
  href: https://artifacts.apis.io/shipstatic-com/well-known/shipstatic-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shipstatic-com-security.txt
- group: agent
  href: https://artifacts.apis.io/shipstatic-com/well-known/shipstatic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipstatic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shipstatic-com/hosts/shipstatic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipstatic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shipstatic-com/vendors/shipstatic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shipstatic-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/shipstatic-com/packages/shipstatic-com-packages.yml
  title: ''
  type: Packages
  url: packages/shipstatic-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shipstatic.com/terms
- group: build
  title: ''
  type: SDKs
  url: https://www.shipstatic.com/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shipstatic.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shipstatic.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shipstatic.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shipstatic.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.shipstatic.com/support
- group: auth
  href: https://artifacts.apis.io/shipstatic-com/security/shipstatic-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shipstatic-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shipstatic-com/security/shipstatic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipstatic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shipstatic.com/
created: '2026-11-24'
description: ShipStatic provides static site hosting with instant deployment, AI‑assisted uploads, and automatic HTTPS. Users can upload files directly or let an AI agent generate static assets, then publish them instantly worldwide via Cloudflare. The platform offers a free tier with no credit‑card required, custom domain support, versioned site history, and a suite of developer tools including CLI, SDKs, and integrations for VS Code, n8n, and GitHub Actions.
image: https://www.shipstatic.com/share.jpg
json_schemas:
- name: GetDeploymentsDeploymentResponse
  property_count: 9
  slug: shipstatic-com-get-deployments-deployment-response
- name: GetDomainsDomainResponse
  property_count: 4
  slug: shipstatic-com-get-domains-domain-response
- name: GetDomainsResponse
  property_count: 2
  slug: shipstatic-com-get-domains-response
- name: PatchDeploymentsDeploymentRequest
  property_count: 1
  slug: shipstatic-com-patch-deployments-deployment-request
- name: PostDeploymentsDeploymentFilesRequest
  property_count: 1
  slug: shipstatic-com-post-deployments-deployment-files-request
- name: PutDomainsDomainRequest
  property_count: 2
  slug: shipstatic-com-put-domains-domain-request
jsonld:
- class_count: 9
  name: Shipstatic Com Context
  property_count: 15
  slug: shipstatic-com-context
layout: provider
modified: '2026-11-24'
name: ShipStatic
nav: Providers
network: true
overview: 'ShipStatic is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hosting, Static Sites, Cloudflare, and Artificial Intelligence.


  The ShipStatic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ShipStatic''s developer surface includes CLI, authentication, getting-started guide, documentation, pricing, support, and 20 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: ShipStatic API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: shipstatic-com-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 35.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.65
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ShipStatic Authentication
  slug: shipstatic-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ShipStatic Domain Security
  slug: shipstatic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ShipStatic Vulnerability Disclosure
  slug: shipstatic-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: shipstatic-com
tags:
- Company
- Hosting
- Static Sites
- Cloudflare
- Artificial Intelligence
website: https://shipstatic.com/
---
