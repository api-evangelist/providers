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
  band: agent-aware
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
    error_semantics: derived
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: CRAClock (Ingenious AI) Agentic Access
  operation_count: 12
  slug: craclock-getingeniousai-com-agentic-access
  summary_line: 12 operations · 6 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://craclock.getingeniousai.com
  baseurl_source: declared
  description: Manage CRAClock license and API keys for authenticating calls to the CRAClock EU Cyber Resilience Act reporting service.
  name: CRAClock (Ingenious AI) Keys API
  slug: craclock-getingeniousai-com-keys-api
- baseURL: https://craclock.getingeniousai.com
  baseurl_source: declared
  description: Register software products with CRAClock, generate CycloneDX SBOMs, run CVE scans and track EU CRA Article 14 reporting deadlines per product.
  name: CRAClock (Ingenious AI) Products API
  slug: craclock-getingeniousai-com-products-api
- baseURL: https://craclock.getingeniousai.com
  baseurl_source: declared
  description: Read CRAClock plan usage such as product and live CVE scan allowances consumed against the current tier.
  name: CRAClock (Ingenious AI) Usage API
  slug: craclock-getingeniousai-com-usage-api
- description: Automated decision-making notice kit API.
  name: ADMT API
  slug: admt-getingeniousai-com-api
- description: AgentBlock API.
  name: AgentBlock API
  slug: agentblock-getingeniousai-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/craclock-getingeniousai-com/capabilities/craclock-getingeniousai-com-capability-edges.yml
  title: CRAClock (Ingenious AI) Business Capability Map
  type: CapabilityMap
  url: capabilities/craclock-getingeniousai-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/craclock-getingeniousai-com/vocabulary/craclock-getingeniousai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/craclock-getingeniousai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/craclock-getingeniousai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/craclock-getingeniousai-com/agentic-access/craclock-getingeniousai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/craclock-getingeniousai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/craclock-getingeniousai-com/plans/craclock-getingeniousai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/craclock-getingeniousai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/craclock-getingeniousai-com/rules/craclock-getingeniousai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/craclock-getingeniousai-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/craclock-getingeniousai-com/authentication/craclock-getingeniousai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/craclock-getingeniousai-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/craclock-getingeniousai-com/lifecycle/craclock-getingeniousai-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/craclock-getingeniousai-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/craclock-getingeniousai-com/lifecycle/craclock-getingeniousai-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/craclock-getingeniousai-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/craclock-getingeniousai-com/errors/craclock-getingeniousai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/craclock-getingeniousai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/craclock-getingeniousai-com/conformance/craclock-getingeniousai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/craclock-getingeniousai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/craclock-getingeniousai-com/llms/craclock-getingeniousai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/craclock-getingeniousai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/craclock-getingeniousai-com/well-known/craclock-getingeniousai-com-breachhunter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/craclock-getingeniousai-com-breachhunter-security.txt
- group: auth
  href: https://artifacts.apis.io/craclock-getingeniousai-com/well-known/craclock-getingeniousai-com-authgateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/craclock-getingeniousai-com-authgateway-security.txt
- group: agent
  href: https://artifacts.apis.io/craclock-getingeniousai-com/well-known/craclock-getingeniousai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/craclock-getingeniousai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/craclock-getingeniousai-com/hosts/craclock-getingeniousai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/craclock-getingeniousai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/craclock-getingeniousai-com/vendors/craclock-getingeniousai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/craclock-getingeniousai-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://console.getingeniousai.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://craclock.getingeniousai.com/guides/craclock-getting-started
- group: auth
  href: https://artifacts.apis.io/craclock-getingeniousai-com/security/craclock-getingeniousai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craclock-getingeniousai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://craclock.getingeniousai.com
- group: docs
  title: ''
  type: Documentation
  url: https://craclock.getingeniousai.com/openapi.json
- group: operate
  title: ''
  type: Contact
  url: https://craclock.getingeniousai.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://craclock.getingeniousai.com/pricing
created: '2026-11-17'
description: CRAClock (Ingenious AI) provides a real‑time compliance clock for software vendors to meet the EU Cyber Resilience Act (CRA) Article 14 reporting requirements. It offers free SBOM generation, readiness checklists, and automated reporting runs, with paid tiers for larger product portfolios. The service targets tiny and solo vendors selling software or connected products into the EU, delivering compliance evidence and a trust page to demonstrate CRA readiness.
image: https://craclock.getingeniousai.com/static/hub-master.jpg
layout: provider
modified: '2026-11-17'
name: CRAClock (Ingenious AI)
nav: Providers
network: true
overview: 'CRAClock (Ingenious AI) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Keys API, Products API, Usage API, and 2 more. Tagged areas include Company, Compliance, SBOM, EU, and Cyber Resilience.


  The CRAClock (Ingenious AI) catalog on APIs.io includes 1 Spectral governance ruleset.


  CRAClock (Ingenious AI)''s developer surface includes authentication, getting-started guide, documentation, pricing, and 20 more developer resources.'
plans:
- name: CRAClock (Ingenious AI) Plans Pricing
  plan_count: 3
  slug: craclock-getingeniousai-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: CRAClock (Ingenious AI) API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: craclock-getingeniousai-com-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.43
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 52.6
    developer_ergonomics: 34.3
    discoverability: 91.1
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CRAClock (Ingenious AI) Authentication
  slug: craclock-getingeniousai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CRAClock (Ingenious AI) Domain Security
  slug: craclock-getingeniousai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: craclock-getingeniousai-com-create-and-scan-product
  slug: craclock-getingeniousai-com-create-and-scan-product
  url: https://artifacts.apis.io/craclock-getingeniousai-com/skills/craclock-getingeniousai-com-create-and-scan-product.md
- name: craclock-getingeniousai-com-manage-keys
  slug: craclock-getingeniousai-com-manage-keys
  url: https://artifacts.apis.io/craclock-getingeniousai-com/skills/craclock-getingeniousai-com-manage-keys.md
slug: craclock-getingeniousai-com
tags:
- Company
- Compliance
- SBOM
- EU
- Cyber Resilience
- Small Business
website: https://craclock.getingeniousai.com
---
