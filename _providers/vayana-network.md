---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    pagination_ratio: false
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
  score: 30.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Enriched API Service ("Flynn") is Vayana GSP's higher-level API suite over the three GSTN peers — the GST Returns portal, the NIC E-Way Bill portal and the IRP e-invoicing portal. "Basic" routes a
  name: Vayana Enriched API Service (EAS)
  slug: vayana-network-enriched-api-service
- description: Vayana GSP's Pass-Through API Service is the thin, last-mile gateway to the GSTN and NIC ecosystems for integrators who want to speak the government contracts directly. The caller populates the govern
  name: Vayana GSP Pass-Through API Service (PAS)
  slug: vayana-network-gsp-pass-through
- baseURL: https://s.api.one.vayana.com
  baseurl_source: declared
  description: The Authorization Suite API from Vayana Network — 4 operation(s) for authorization suite.
  name: Vayana Network Authorization Suite API
  slug: vayana-network-authorization-suite-api
- baseURL: https://s.api.one.vayana.com
  baseurl_source: declared
  description: The Compliance Suite API from Vayana Network — 27 operation(s) for compliance suite.
  name: Vayana Network Compliance Suite API
  slug: vayana-network-compliance-suite-api
- baseURL: https://s.api.one.vayana.com
  baseurl_source: declared
  description: The Support Suite API from Vayana Network — 3 operation(s) for support suite.
  name: Vayana Network Support Suite API
  slug: vayana-network-support-suite-api
- baseURL: https://s.api.one.vayana.com
  baseurl_source: declared
  description: The Verification Suite API from Vayana Network — 30 operation(s) for verification suite.
  name: Vayana Network Verification Suite API
  slug: vayana-network-verification-suite-api
artifact_total: 16
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.vayana.com/blogs/feed/
- group: other
  href: https://artifacts.apis.io/vayana-network/capabilities/vayana-network-capability-edges.yml
  title: Vayana Network Business Capability Map
  type: CapabilityMap
  url: capabilities/vayana-network-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/vayana-network/overlays/vayana-network-atlas-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vayana-network-atlas-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.vayana.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://atlas.vayana.com/developer-landing-page/
- group: docs
  title: ''
  type: Documentation
  url: https://s.docs.atlas.vayana.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.enriched-api.vayana.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.enriched-api.vayana.com/1s0-getting-started/
- group: start
  title: ''
  type: SignUp
  url: https://docs.enriched-api.vayana.com/1s1-onboarding/
- group: operate
  title: ''
  type: Support
  url: https://www.vayana.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.vayana.com/blogs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vayana.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vayana
- group: auth
  href: https://artifacts.apis.io/vayana-network/authentication/vayana-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vayana-network-authentication.yml
- group: design
  href: https://artifacts.apis.io/vayana-network/conventions/vayana-network-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vayana-network-conventions.yml
- group: design
  href: https://artifacts.apis.io/vayana-network/errors/vayana-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vayana-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vayana-network/lifecycle/vayana-network-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vayana-network-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vayana-network/lifecycle/vayana-network-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/vayana-network-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vayana-network/conformance/vayana-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vayana-network-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vayana-network/conformance/vayana-network-conformance.yml
  title: ''
  type: Compliance
  url: conformance/vayana-network-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vayana-network/security/vayana-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vayana-network-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vayana-network/plans/vayana-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vayana-network-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vayana-network/rate-limits/vayana-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vayana-network-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/vayana-network/packages/vayana-network-packages.yml
  title: ''
  type: Packages
  url: packages/vayana-network-packages.yml
- group: start
  href: https://artifacts.apis.io/vayana-network/sandbox/vayana-network-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vayana-network-sandbox.yml
- group: design
  href: https://artifacts.apis.io/vayana-network/data-model/vayana-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vayana-network-data-model.yml
- group: agent
  href: https://artifacts.apis.io/vayana-network/mcp/vayana-network-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/vayana-network-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vayana-network/llms/vayana-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vayana-network-llms.txt
- group: agent
  href: https://artifacts.apis.io/vayana-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/vayana-network/privacy/vayana-network-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vayana-network-privacy-policy.yml
created: '2026-09-02'
description: 'Vayana (legal entity Vay Network Services Pvt. Ltd., founded 2016, headquartered in Pune, India) operates India''s trade credit infrastructure network, connecting buyers, sellers, banks and NBFCs across supply chains, and is a GSTN-authorized GST Suvidha Provider (GSP). Its developer surface spans three published programs: Vayana Atlas, an API marketplace for trade and compliance covering identity/business verification (PAN, GSTIN, Aadhaar, MCA, Udyam, EPF, bank account, vehicle, voter ID) alongside GST e-invoicing and E-Way Bill operations; the Enriched API Service (EAS), a higher-level wrapper adding bulk processing, PDF generation and long-running task handling over the GSTN, NIC E-Way Bill and IRP e-invoicing peers; and Vayana GSP Pass-Through API Service (PAS), a thin encrypted gateway to the same government ecosystems. Authentication across all three runs through Vayana''s own SSO service (internally "theodore"), and sensitive values are RSA/AES encrypted in transit above
  TLS.'
finops:
- has_sources: true
  method: derived
  name: Vayana Network Finops
  primary_unit: ''
  service_category: ''
  slug: vayana-network-finops
  template: true
image: https://www.vayana.com/wp-content/uploads/2022/11/vayana-logo-1.svg
layout: provider
modified: '2026-10-06'
name: Vayana Network
nav: Providers
network: true
overview: 'Vayana Network publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authorization Suite API, Compliance Suite API, Support Suite API, and 3 more. Tagged areas include Company, Trade Finance, Supply Chain Finance, Tax Compliance, and E-Invoicing.


  The Vayana Network catalog on APIs.io includes 1 Spectral governance ruleset.


  Vayana Network''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, authentication, and 23 more developer resources.'
plans:
- name: Vayana Network Plans Pricing
  plan_count: 0
  slug: vayana-network-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Vayana Network Rate Limits
  slug: vayana-network-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Vayana Network API Rules
  rule_count: 47
  severity_counts:
    error: 29
    hint: 0
    info: 5
    warn: 13
  slug: vayana-network-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 13.3
      score: 20.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.55
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 43.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vayana-network/vayana-network-2026-10-11T131651.png
security:
- kind: authentication
  name: Vayana Network Authentication
  slug: vayana-network-authentication
  summary_line: http/apiKey · 6 schemes
- kind: domain-security
  name: Vayana Network Domain Security
  slug: vayana-network-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: vayana-network-bulk-and-async-tasks
  slug: vayana-network-bulk-and-async-tasks
  url: https://artifacts.apis.io/vayana-network/skills/vayana-network-bulk-and-async-tasks.md
- name: vayana-network-issue-gst-einvoice
  slug: vayana-network-issue-gst-einvoice
  url: https://artifacts.apis.io/vayana-network/skills/vayana-network-issue-gst-einvoice.md
- name: vayana-network-move-goods-eway-bill
  slug: vayana-network-move-goods-eway-bill
  url: https://artifacts.apis.io/vayana-network/skills/vayana-network-move-goods-eway-bill.md
- name: vayana-network-verify-counterparty
  slug: vayana-network-verify-counterparty
  url: https://artifacts.apis.io/vayana-network/skills/vayana-network-verify-counterparty.md
slug: vayana-network
tags:
- Company
- Trade Finance
- Supply Chain Finance
- Tax Compliance
- E-Invoicing
- GST
- Identity Verification
- KYC
- India
- Embedded Finance
- Government
- Logistics
website: https://www.vayana.com/
---
