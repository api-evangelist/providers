---
access_model:
  confidence: high
  label: Free plan plus paid tiers; API credits sold separately
  onboarding: unknown
  pricing: freemium
  public: true
  source:
  - https://www.rb2b.com/pricing
  - https://ui.api.rb2b.com/signup
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
  score: 26.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Credit-metered Identification endpoints that convert anonymous web signals (IP addresses) into business identifiers — POST /ip_to_company, POST /ip_to_hem (hashed email, ranked by confidence) and POST
  name: RB2B Identification API
  slug: rb2b-identification-api
- description: 'Credit-metered Enrichment endpoints that take a known identifier — hashed email (MD5), plaintext email, or LinkedIn slug — and return additional B2B attributes: POST /hem_to_linkedin, /hem_to_best_lin'
  name: RB2B Enrichment API
  slug: rb2b-enrichment-api
- description: The domain-management and usage API for RB2B OEM partners embedding RB2B identification inside their own platforms — POST /add_domain, POST /delete_domain, GET /domains and GET /credit_usage, authenti
  name: RB2B OEM Partner API
  slug: rb2b-oem-partner-api
- description: 'The RB2B JavaScript pixel installed in a site header (or via Google Tag Manager / Segment / RudderStack / Shopify / Webflow / WordPress / HubSpot CMS / Wix / Next.js / React / Angular) is the primary '
  name: RB2B Pixel and Destination Webhooks
  slug: rb2b-pixel-webhooks
artifact_total: 16
asyncapis:
- description: ''
  name: Rb2B Webhooks
  slug: rb2b-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.rb2b.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.rb2b.com/en/
- group: operate
  title: ''
  type: Support
  url: https://support.rb2b.com/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.rb2b.com/en/collections/7815667-script-installation
- group: company
  title: ''
  type: Blog
  url: https://www.rb2b.com/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rb2b.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://ui.api.rb2b.com/signup
- group: start
  title: ''
  type: Login
  url: https://ui.api.rb2b.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rb2b.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rb2b.com/privacy-policy
- group: company
  title: ''
  type: Partner
  url: https://www.rb2b.com/partner
- group: other
  title: ''
  type: APIs
  url: https://retention.com/apis
- group: start
  title: ''
  type: APIPortal
  url: https://ui.api.rb2b.com
- group: company
  title: ''
  type: APIPartnerProgram
  url: https://support.rb2b.com/en/articles/12579426-rb2b-s-oem-partner-program
- group: build
  title: ''
  type: Library
  url: https://library.rb2b.com
- group: operate
  title: ''
  type: Contact
  url: mailto:support@rb2b.com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/RetentionAdam
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rb2b
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/retentiondotcom/
- group: agent
  href: https://artifacts.apis.io/rb2b/llms/rb2b-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rb2b-llms.txt
- group: agent
  href: https://artifacts.apis.io/rb2b/mcp/rb2b-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rb2b-mcp.yml
- group: build
  href: https://artifacts.apis.io/rb2b/mcp/rb2b-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rb2b-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/rb2b/packages/rb2b-packages.yml
  title: ''
  type: Packages
  url: packages/rb2b-packages.yml
- group: build
  href: https://artifacts.apis.io/rb2b/packages/rb2b-packages.yml
  title: ''
  type: SDKs
  url: packages/rb2b-packages.yml
- group: build
  href: https://artifacts.apis.io/rb2b/cli/rb2b-cli.yml
  title: ''
  type: CLI
  url: cli/rb2b-cli.yml
- group: auth
  href: https://artifacts.apis.io/rb2b/authentication/rb2b-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rb2b-authentication.yml
- group: design
  href: https://artifacts.apis.io/rb2b/errors/rb2b-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/rb2b-error-codes.yml
- group: design
  href: https://artifacts.apis.io/rb2b/conventions/rb2b-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rb2b-conventions.yml
- group: operate
  href: https://artifacts.apis.io/rb2b/rate-limits/rb2b-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rb2b-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rb2b/plans/rb2b-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rb2b-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rb2b/lifecycle/rb2b-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rb2b-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/rb2b/changelog/rb2b-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rb2b-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.rb2b.com/en/articles/10442291-changelog
- group: design
  href: https://artifacts.apis.io/rb2b/conformance/rb2b-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rb2b-conformance.yml
- group: auth
  href: https://artifacts.apis.io/rb2b/conformance/rb2b-conformance.yml
  title: ''
  type: Compliance
  url: conformance/rb2b-conformance.yml
- group: design
  href: https://artifacts.apis.io/rb2b/asyncapi/rb2b-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rb2b-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rb2b/components/rb2b-components.yml
  title: ''
  type: Components
  url: components/rb2b-components.yml
- group: design
  href: https://artifacts.apis.io/rb2b/data-model/rb2b-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rb2b-data-model.yml
- group: agent
  href: https://artifacts.apis.io/rb2b/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/rb2b/security/rb2b-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rb2b-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rb2b/security/rb2b-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rb2b-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rb2b/terms/rb2b-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rb2b-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rb2b/privacy/rb2b-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rb2b-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rb2b/compliance/rb2b-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rb2b-compliance.yml
- group: other
  href: https://artifacts.apis.io/rb2b/eligibility/rb2b-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rb2b-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rb2b/ai-preferences/rb2b-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rb2b-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rb2b/data-license/rb2b-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rb2b-data-license.yml
created: '2026-05-25'
description: RB2B is a US-focused B2B website visitor identification platform that resolves anonymous web traffic into person-level leads — names, LinkedIn profiles, hashed and plaintext business emails, mobile ad IDs, and full business profiles — and pushes them to sales, marketing, and ad-tech systems. The product is delivered as a JavaScript pixel plus a knowledge- base and pipeline of 50+ destination integrations (Slack, Microsoft Teams, Salesforce, HubSpot, Clay, Zapier, Apollo, Customer.io, Demandbase, and others), with global company-level identification and US-only person- level resolution. RB2B operates a separate API Partner Program at api.rb2b.com/api/v1 that exposes credit-metered Identification endpoints (IP → Company, IP → HEM, IP → MAID) and Enrichment endpoints (HEM/Email → LinkedIn, HEM/Email → Business Profile, HEM/Email → MAID, LinkedIn → Hashed Emails, LinkedIn → Personal Email, LinkedIn → Mobile Phone, LinkedIn → Business Profile) for SaaS developers, GTM engineers,
  retailers, and ad-tech platforms that want to embed identity resolution into their own apps and identity graphs. A separate OEM Partner API at app.rb2b.com/api/v1 manages authorized domains and credit usage for partners embedding RB2B in their own products. RB2B publishes no OpenAPI; the only machine-readable description of its API is its own first-party MCP server, @rb2b/rb2b-apis-mcp, which exposes 19 tools over the same endpoints. The platform is SOC 2 Type 2 certified and CCPA compliant.
finops:
- has_sources: true
  method: derived
  name: RB2B Finops
  primary_unit: up to 5 domains
  service_category: ''
  slug: rb2b-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rb2b.png
layout: provider
mcp_servers:
- description: ''
  name: RB2B MCP Server
  slug: rb2b-apis-mcp
- description: RB2B publishes a first-party local (stdio) MCP server, @rb2b/rb2b-apis-mcp, that exposes the RB2B Identity / Enrichment API Partner Program surface (https://api.rb2b.com/api/v1) as 19 MCP tools for Cl
  name: RB2B MCP Server
  slug: rb2b
modified: '2026-08-12'
name: RB2B
nav: Providers
network: true
overview: 'RB2B is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Identity Resolution, Visitor Identification, B2B Data, Lead Generation, and Sales Intelligence.


  The RB2B catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  RB2B''s developer surface includes documentation, support, getting-started guide, engineering blog, pricing, signup flow, CLI, and 40 more developer resources.'
plans:
- name: RB2B Plans Pricing
  plan_count: 6
  slug: rb2b-plans-pricing
- name: RB2B Price Estimates
  plan_count: 0
  slug: rb2b-price-estimates
random_paper: 0
rate_limits:
- limit_count: 2
  name: RB2B Rate Limits
  slug: rb2b-rate-limits
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 59.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.07
  coverage:
    artifact_dirs: 31
    catalog_earned: 63.0
    catalog_earned_first_party: 20.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 66.9
    discoverability: 78.6
    operational_transparency: 50.0
  previous_composite: 61.1
  provenance:
    conformance: first-party
    mcp: first-party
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
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rb2b/rb2b-2026-06-20T192625.png
security:
- kind: authentication
  name: RB2B Authentication
  slug: rb2b-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RB2B Domain Security
  slug: rb2b-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: RB2B Trust Center
  slug: rb2b-trust-center
  summary_line: SOC 2 Type 2, CCPA, GDPR
skill_count: 2
skills:
- name: Authorize an OEM domain and receive visitor webhooks
  slug: rb2b-oem-domain-and-webhook-setup
  url: https://artifacts.apis.io/rb2b/skills/rb2b-oem-domain-and-webhook-setup.md
- name: Resolve an anonymous visitor to a named person
  slug: rb2b-resolve-visitor-identity
  url: https://artifacts.apis.io/rb2b/skills/rb2b-resolve-visitor-identity.md
slug: rb2b
tags:
- Identity Resolution
- Visitor Identification
- B2B Data
- Lead Generation
- Sales Intelligence
- Marketing
- Data Enrichment
- LinkedIn Enrichment
- Hashed Email
- Mobile Ad ID
- Firmographics
- Webhook
- Pixel
- AdTech
- Identity Graph
- MCP
website: https://www.rb2b.com
---
