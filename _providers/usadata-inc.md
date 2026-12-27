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
  band: agent-aware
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Publicly served SOAP 1.1 / 1.2 web service behind the USADATA Leads Portal and Leads Module. The WSDL is served anonymously from the production API host and declares 24 operations covering the full li
  name: USADATA Leads Engine Service (SOAP)
  slug: leads-engine
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/usadata-inc/rate-limits/usadata-inc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usadata-inc-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.usadata.com/resources/news?format=rss
- group: auth
  href: https://artifacts.apis.io/usadata-inc/security/usadata-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usadata-inc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/usadata-inc/authentication/usadata-inc-authentication.yml
  title: Authentication
  type: Authentication
  url: authentication/usadata-inc-authentication.yml
- group: design
  href: https://artifacts.apis.io/usadata-inc/errors/usadata-inc-error-codes.yml
  title: Error Catalog
  type: ErrorCatalog
  url: errors/usadata-inc-error-codes.yml
- group: design
  href: https://artifacts.apis.io/usadata-inc/conventions/usadata-inc-conventions.yml
  title: API Conventions
  type: Conventions
  url: conventions/usadata-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/usadata-inc/data-model/usadata-inc-data-model.yml
  title: Data Model
  type: DataModel
  url: data-model/usadata-inc-data-model.yml
- group: design
  href: https://artifacts.apis.io/usadata-inc/lifecycle/usadata-inc-lifecycle.yml
  title: Lifecycle
  type: Lifecycle
  url: lifecycle/usadata-inc-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/usadata-inc/plans/usadata-inc-plans-pricing.yml
  title: Plans and Pricing
  type: Plans
  url: plans/usadata-inc-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/usadata-inc/mcp/usadata-inc-mcp.yml
  title: MCP Server (candidate, derived from the Leads Engine WSDL)
  type: MCPServer
  url: mcp/usadata-inc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/usadata-inc/skills/_index.yml
  title: Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: Sign Up
  type: SignUp
  url: https://www.sl360.com/signup
- group: docs
  title: Leads Engine API Reference (ASP.NET service help page)
  type: APIReference
  url: https://leadsengine.usadata.com/service.asmx
- group: company
  title: Website
  type: Website
  url: https://www.usadata.com/
- group: other
  title: APIs and Integrations
  type: APIs
  url: https://www.usadata.com/products/apis
- group: company
  title: Blog
  type: Blog
  url: https://www.usadata.com/resources/news
- group: operate
  title: Support
  type: Support
  url: https://www.usadata.com/contact
- group: operate
  title: Help Center
  type: HelpCenter
  url: https://www.usadata.com/resources/learning-lab
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.usadata.com/termsofuse
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.usadata.com/privacy-policy
- group: start
  title: Login
  type: Login
  url: https://www.sl360.com/signin/
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/usadata
- group: agent
  href: https://artifacts.apis.io/usadata-inc/llms/usadata-inc-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/usadata-inc-llms.txt
- group: design
  href: https://artifacts.apis.io/usadata-inc/conformance/usadata-inc-conformance.yml
  title: Conformance
  type: Conformance
  url: conformance/usadata-inc-conformance.yml
- group: design
  href: https://artifacts.apis.io/usadata-inc/components/usadata-inc-components.yml
  title: Embedded Components (Leads Module)
  type: Components
  url: components/usadata-inc-components.yml
- group: start
  href: https://artifacts.apis.io/usadata-inc/sandbox/usadata-inc-sandbox.yml
  title: Sandbox
  type: Sandbox
  url: sandbox/usadata-inc-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/usadata-inc/terms/usadata-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/usadata-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/usadata-inc/privacy/usadata-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usadata-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/usadata-inc/eligibility/usadata-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/usadata-inc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/usadata-inc/data-license/usadata-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/usadata-inc-data-license.yml
created: '2026-07-17'
description: USADATA is a data and marketing intelligence company founded in 1998 and headquartered in New York City, backed by Insight Partners. It maintains a database of 260+ million US consumer records, 15+ million businesses, and 190 million households, updated monthly, and provides audience intelligence, data enrichment, hygiene, and omnichannel campaign activation. Products include the SL360 self-serve audience platform, Hailey AI conversational audience builder, a white-label Leads Portal with an embeddable Leads Module, and RESTful APIs for real-time and batch enrichment, audience building, hygiene (address standardization, NCOA, dedup, deceased suppression), and matchback attribution, with integrations into Salesforce, HubSpot, Marketo, and other CRM and marketing platforms. One machine-readable contract is published — the Leads Engine SOAP service at leadsengine.usadata.com serves a WSDL anonymously declaring 24 operations for counts, pricing, ordering, suppression, address lookup
  and geography. The REST APIs the marketing site advertises publish no spec, and API credentials are sales-gated with no developer portal, no reference documentation and no self-service sign-up.
image: https://static1.squarespace.com/static/69dd1686c455113b9719b22c/t/69dd16cec455113b9719c333/1723120623587/USD_logo_1C_NEBULON.png
layout: provider
mcp_servers:
- description: USADATA ships no MCP server. Searched the docs, npm, and the MCP registries on 2026-08-13 and found nothing first-party. What follows is a CANDIDATE tool set derived one-for-one from the 24 operations
  name: MCP Server (candidate, derived from the Leads Engine WSDL)
  slug: mcp-server-candidate-derived-from-the-leads-engine-wsdl
modified: '2026-10-06'
name: USADATA
nav: Providers
network: true
overview: 'USADATA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Marketing, Data Enrichment, and Audience Targeting.


  USADATA''s developer surface includes authentication, signup flow, API reference, engineering blog, support, sandbox, and 24 more developer resources.'
plans:
- name: USADATA Plans Pricing
  plan_count: 0
  slug: usadata-inc-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: USADATA Rate Limits
  slug: usadata-inc-rate-limits
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 32.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.92
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.9
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/usadata-inc/usadata-inc-2026-09-02T165227.png
security:
- kind: authentication
  name: USADATA Authentication
  slug: usadata-inc-authentication
  summary_line: custom-soap-body-credential · 1 scheme
- kind: domain-security
  name: USADATA Domain Security
  slug: usadata-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Run large USADATA counts asynchronously
  slug: usadata-inc-async-counts
  url: https://artifacts.apis.io/usadata-inc/skills/usadata-inc-async-counts.md
- name: Count and order a USADATA mailing list
  slug: usadata-inc-count-and-order-a-list
  url: https://artifacts.apis.io/usadata-inc/skills/usadata-inc-count-and-order-a-list.md
- name: Resolve USADATA geography and addresses
  slug: usadata-inc-geography-and-address
  url: https://artifacts.apis.io/usadata-inc/skills/usadata-inc-geography-and-address.md
slug: usadata-inc
tags:
- Company
- Data
- Marketing
- Data Enrichment
- Audience Targeting
- Data Hygiene
- Direct Mail
- Leads
- SOAP
- Mailing Lists
website: https://www.usadata.com/
---
