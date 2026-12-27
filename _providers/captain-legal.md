---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Official remote MCP server (Streamable HTTP) for Captain.Legal. No account or API key is required to browse the catalogue and generate a watermarked preview. It exposes five tools that are called in o
  name: Captain.Legal MCP Server
  slug: captain-legal-mcp-server
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/captain-legal/plans/captain-legal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/captain-legal-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/captain-legal/conventions/captain-legal-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/captain-legal-conventions.yml
- group: design
  href: https://artifacts.apis.io/captain-legal/conventions/captain-legal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/captain-legal-conventions.yml
- group: auth
  href: https://artifacts.apis.io/captain-legal/authentication/captain-legal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/captain-legal-authentication.yml
- group: agent
  href: https://artifacts.apis.io/captain-legal/llms/captain-legal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/captain-legal-llms.txt
- group: agent
  href: https://artifacts.apis.io/captain-legal/mcp/captain-legal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/captain-legal-mcp.yml
- group: agent
  href: https://artifacts.apis.io/captain-legal/well-known/captain-legal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/captain-legal-well-known.yml
- group: other
  href: https://artifacts.apis.io/captain-legal/hosts/captain-legal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/captain-legal-hosts.yml
- group: build
  href: https://artifacts.apis.io/captain-legal/integrations/captain-legal-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/captain-legal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/captain-legal/vendors/captain-legal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/captain-legal-vendors.yml
- group: auth
  href: https://artifacts.apis.io/captain-legal/security/captain-legal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/captain-legal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.captain.legal/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.captain.legal/
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.captain.legal/docs/en/
- group: company
  title: ''
  type: Blog
  url: https://www.captain.legal/us/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.captain.legal/fr/tarifs.html
- group: start
  title: ''
  type: Login
  url: https://www.captain.legal/us/account/login.html
- group: operate
  title: ''
  type: Support
  url: https://www.captain.legal/us/contact.html
- group: operate
  title: ''
  type: FAQ
  url: https://www.captain.legal/us/faq.html
- group: company
  title: ''
  type: About
  url: https://www.captain.legal/us/about.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.captain.legal/us/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.captain.legal/us/privacy.html
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.captain.legal/us/legal-notice.html
- group: other
  title: ''
  type: X
  url: https://x.com/legal_captain
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Captainlegal
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/captain.legal/
- group: commercial
  href: https://artifacts.apis.io/captain-legal/terms/captain-legal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/captain-legal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/captain-legal/privacy/captain-legal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/captain-legal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/captain-legal/eligibility/captain-legal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/captain-legal-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/captain-legal/data-license/captain-legal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/captain-legal-data-license.yml
created: '2026-11-03'
description: Captain.Legal is an online legal document service that lets individuals and businesses create compliant legal documents in minutes -- contracts, leases, articles of incorporation, prenuptial and settlement agreements and more -- through an interactive questionnaire, with a free preview and payment for the final file. Its site says it is trusted by 50,000+ users and available in 21 countries across Europe, North Africa and the Americas. It publishes an official remote MCP server (mcp.captain.legal) that exposes its catalogue of 1,100+ templates to AI assistants such as Claude, ChatGPT, Cursor and VS Code.
examples:
- key_count: 5
  name: Captain.Legal Mcp Tools List
  slug: captain-legal-mcp-tools-list
image: https://www.captain.legal/og/home/us.webp
json_schemas:
- name: Generate document preview input
  property_count: 4
  slug: captain-legal-generate-document-input
- name: Check order status input
  property_count: 2
  slug: captain-legal-get-document-status-input
- name: Get document requirements input
  property_count: 3
  slug: captain-legal-get-requirements-input
- name: List document types input
  property_count: 6
  slug: captain-legal-list-document-types-input
- name: Create secure payment link input
  property_count: 2
  slug: captain-legal-purchase-document-input
layout: provider
mcp_servers:
- description: Official remote MCP server (Streamable HTTP) for Captain.Legal. Exposes the legal document template catalogue to AI assistants; no account or API key is required to browse the catalogue and generate a
  name: Captain.Legal MCP Server
  slug: captain-legal-mcp-server
modified: '2026-11-03'
name: Captain.Legal
nav: Providers
network: true
overview: 'Captain.Legal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Documents, Contracts, and Templates.


  Captain.Legal''s developer surface includes authentication, documentation, engineering blog, pricing, support, FAQ, YouTube channel, and 23 more developer resources.'
plans:
- name: Captain.Legal Plans Pricing
  plan_count: 2
  slug: captain-legal-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Captain.Legal Rate Limits
  slug: captain-legal-rate-limits
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 35.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.58
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.0
    catalog_earned_first_party: 8.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 22.1
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/captain-legal/captain-legal-2026-12-08T195342.png
security:
- kind: authentication
  name: Captain.Legal Authentication
  slug: captain-legal-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Captain.Legal Domain Security
  slug: captain-legal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: captain-legal
tags:
- Company
- Legal
- Legal Documents
- Contracts
- Templates
- Legal Tech
- MCP
- AI Assistant
website: https://www.captain.legal/
---
