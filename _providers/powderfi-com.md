---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 31.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Powder Agentic Access
  operation_count: 5
  slug: powderfi-com-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.powderfi.com
  baseurl_source: declared
  description: The /accounts API from Powder, for /accounts.
  name: Powder /accounts API
  slug: powderfi-com-accounts-api
- baseURL: https://api.powderfi.com
  baseurl_source: declared
  description: The /configure_webhook API from Powder, for /configure_webhook.
  name: Powder /configure Webhook API
  slug: powderfi-com-configure-webhook-api
- baseURL: https://api.powderfi.com
  baseurl_source: declared
  description: The /file_uploads API from Powder, for /file_uploads.
  name: Powder /file Uploads API
  slug: powderfi-com-file-uploads-api
- baseURL: https://api.powderfi.com
  baseurl_source: declared
  description: The /file_uploads/{id} API from Powder, for /file_uploads/{id}.
  name: Powder /file Uploads/{id} API
  slug: powderfi-com-file-uploads-id-api
- baseURL: https://api.powderfi.com
  baseurl_source: declared
  description: The /file_uploads/{id}/data API from Powder, for /file_uploads/{id}/data.
  name: Powder /file Uploads/{id}/data API
  slug: powderfi-com-file-uploads-id-data-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/powderfi-com/agentic-access/powderfi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/powderfi-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/powderfi-com/rules/powderfi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/powderfi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/powderfi-com/vocabulary/powderfi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/powderfi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/powderfi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/powderfi-com/cli/powderfi-com-cli.yml
  title: ''
  type: CLI
  url: cli/powderfi-com-cli.yml
- group: design
  href: https://artifacts.apis.io/powderfi-com/conventions/powderfi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/powderfi-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/powderfi-com/sandbox/powderfi-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/powderfi-com-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.powderfi.com/
- group: auth
  href: https://artifacts.apis.io/powderfi-com/security/powderfi-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/powderfi-com-trust-center.yml
- group: design
  href: https://artifacts.apis.io/powderfi-com/errors/powderfi-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/powderfi-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/powderfi-com/errors/powderfi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/powderfi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/powderfi-com/conformance/powderfi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/powderfi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/powderfi-com/llms/powderfi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/powderfi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/powderfi-com/hosts/powderfi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/powderfi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/powderfi-com/vendors/powderfi-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/powderfi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/powderfi-com/packages/powderfi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/powderfi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/powderfi-com/packages/powderfi-com-packages.yml
  title: ''
  type: Packages
  url: packages/powderfi-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/powderfi-com/authentication/powderfi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/powderfi-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.powderfi.com/
- group: auth
  href: https://artifacts.apis.io/powderfi-com/security/powderfi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powderfi-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.powderfi.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.powderfi.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.powderfi.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.powderfi.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.powderfi.com/login
- group: company
  title: ''
  type: About
  url: https://www.powderfi.com/about
- group: operate
  title: ''
  type: FAQ
  url: https://www.powderfi.com/faq
- group: company
  title: ''
  type: Partners
  url: https://docs.powderfi.com/docs/partners
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/PowderFi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/powderfinance/
created: '2026-12-23'
description: Powder (Powder Finance, Inc.) builds AI agents that automate document analysis and data extraction for wealth management, financial operations and compliance. Its Powder API lets firms and integration partners upload financial documents such as brokerage, 401k and IRA statements, tax forms, insurance forms, wills, trusts and balance sheets (PDF, PNG, JPEG, XLSX), track asynchronous processing status, configure webhooks, and retrieve the extracted holdings, transactions and account data as structured JSON. Powder ToGo embeds the parsing engine in partner platforms, and a Python CLI (powder-cli) supports scripted, non-interactive use. Backed by Y Combinator.
image: https://framerusercontent.com/assets/b4EjezC1otRTsTxjYz0mVtKOnc.png
layout: provider
modified: '2026-12-23'
name: Powder
nav: Providers
network: true
overview: 'Powder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including /accounts API, /configure Webhook API, /file Uploads API, and 2 more. Tagged areas include Company, Document AI, Data Extraction, Wealth Management, and Financial Services.


  The Powder catalog on APIs.io includes 1 Spectral governance ruleset.


  Powder''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 23 more developer resources.'
plans:
- name: Powder Plans Pricing
  plan_count: 0
  slug: powderfi-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Powder Rate Limits
  slug: powderfi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Powder API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: powderfi-com-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.76
  coverage:
    artifact_dirs: 23
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 60.1
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Powder Authentication
  slug: powderfi-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Powder Domain Security
  slug: powderfi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Powder Trust Center
  slug: powderfi-com-trust-center
  summary_line: SOC 2 Type 2
skill_count: 1
skills:
- name: extract-statement-data
  slug: powderfi-com-extract-statement-data
  url: https://artifacts.apis.io/powderfi-com/skills/powderfi-com-extract-statement-data.md
slug: powderfi-com
tags:
- Company
- Document AI
- Data Extraction
- Wealth Management
- Financial Services
- Fintech
- Compliance
- Artificial Intelligence
website: https://www.powderfi.com/
---
