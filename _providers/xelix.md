---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/xelix/plans/xelix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xelix-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://xelix.com/resources/rss.xml
- group: auth
  href: https://artifacts.apis.io/xelix/security/xelix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xelix-domain-security.yml
- group: build
  href: https://artifacts.apis.io/xelix/packages/xelix-packages.yml
  title: ''
  type: Packages
  url: packages/xelix-packages.yml
- group: agent
  href: https://artifacts.apis.io/xelix/llms/xelix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xelix-llms.txt
- group: design
  href: https://artifacts.apis.io/xelix/lifecycle/xelix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xelix-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/xelix/security/xelix-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/xelix-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.xelix.com/
- group: company
  title: ''
  type: Website
  url: https://xelix.com
- group: company
  title: ''
  type: About
  url: https://xelix.com/about-us
- group: start
  title: ''
  type: Login
  url: https://ap.xelix.com/login
- group: operate
  title: ''
  type: Support
  url: https://community.xelix.com/
- group: company
  title: ''
  type: Blog
  url: https://xelix.com/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xelix.com/xelix-privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xelixdev
- group: operate
  title: ''
  type: StatusPage
  url: https://status.xelix.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.xelix.com/
- group: operate
  title: ''
  type: Contact
  url: https://xelix.com/contact-us/
- group: other
  href: https://artifacts.apis.io/xelix/privacy/xelix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xelix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xelix/compliance/xelix-compliance.yml
  title: ''
  type: Attestations
  url: compliance/xelix-compliance.yml
created: '2026-07-17'
description: Xelix is a London-based company (with a US office in Wilmington, DE) providing an AI-powered Accounts Payable control platform that bolts onto existing ERP, P2P, and email systems. Its five modules — Transactions (duplicate/incorrect payment and fraud prevention), Statements (supplier statement reconciliation), Helpdesk (generative-AI vendor query resolution), Vendors (master vendor data cleansing), and Reports — process 115M+ invoices annually for 200+ global customers. Backed by Insight Partners ($160M raised July 2025 to advance agentic AI in AP). Xelix is ISO 27001 and SOC 2 certified, GDPR compliant, hosted on AWS (EU/US/UK data residency), and publishes a Vanta trust center and an UptimeRobot status page. Integration is file-based (daily SFTP transfer of invoice, workflow, and master vendor data) plus optional SSO and email integrations; the company publishes no public developer portal or documented API surface, though its platform runs on api.xelix.com and its engineering
  team maintains open-source Python/Rust packages on GitHub (xelixdev).
image: https://xelix.com/hubfs/og_image.jpg
layout: provider
modified: '2026-10-06'
name: Xelix
nav: Providers
network: true
overview: 'Xelix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounts Payable, Financial Technology, Artificial Intelligence, and Fraud Prevention.


  Xelix''s developer surface includes support, engineering blog, and 18 more developer resources.'
plans:
- name: Xelix Plans Pricing
  plan_count: 0
  slug: xelix-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    base: 16.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.92
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xelix/xelix-2026-09-02T171108.png
security:
- kind: domain-security
  name: Xelix Domain Security
  slug: xelix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Xelix Trust Center
  slug: xelix-trust-center
  summary_line: ISO 27001, SOC 2, GDPR
slug: xelix
tags:
- Company
- Accounts Payable
- Financial Technology
- Artificial Intelligence
- Fraud Prevention
- Invoice Processing
- Vendor Management
- Procure-to-Pay
- Reconciliation
- Procurement
website: https://xelix.com
---
