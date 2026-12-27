---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: LaminarForge Agentic Access
  operation_count: 212
  slug: laminarforge-dev-agentic-access
  summary_line: 212 operations · 36 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://lf-format-utils.laminarforge.dev
  baseurl_source: declared
  description: LaminarForge Format Utils is a production-ready utility API for data and text format conversion. Convert between JSON, CSV, XML and YAML; reformat strings between camelCase, snake_case, kebab-case, Pa
  name: LaminarForge Format Utils API
  slug: laminarforge-dev-format-utils-api
- baseURL: https://lf-format-utils.laminarforge.dev
  baseurl_source: declared
  description: The LaminarForge Platform API exposes the shared platform endpoints available on every LaminarForge worker. Check service health; create, list, revoke and manage API keys; read usage and daily limits;
  name: LaminarForge Platform API
  slug: laminarforge-dev-platform-api
- baseURL: https://lf-agent-tools.laminarforge.dev
  baseurl_source: declared
  description: LaminarForge Agent Tools is a suite of AI-agent utilities. Extract structured data from unstructured text; generate OpenAI-compatible tool schemas from a description; classify content safety across ca
  name: LaminarForge Agent Tools API
  slug: laminarforge-dev-agent-tools-api
- baseURL: https://lf-business-utils.laminarforge.dev
  baseurl_source: declared
  description: 'LaminarForge Business Utils is a business data and finance utility API. Get detailed country information including ISO codes, currencies, languages and phone prefixes; list all countries with filters '
  name: LaminarForge Business Utils API
  slug: laminarforge-dev-business-utils-api
- baseURL: https://lf-image-utils.laminarforge.dev
  baseurl_source: declared
  description: LaminarForge Image Utils is an image processing utility API. Generate QR codes and code128-style barcodes as SVG; read EXIF metadata and GPS from JPEG and TIFF images; extract dominant colors and colo
  name: LaminarForge Image Utils API
  slug: laminarforge-dev-image-utils-api
- baseURL: https://lf-format-utils.laminarforge.dev
  baseurl_source: declared
  description: The LaminarForge Pricing API describes the per-call cost of using the LaminarForge marketplace over the x402 pay-per-call rail. It lists every endpoint and its exact price in USDC base units plus a hu
  name: LaminarForge Pricing API
  slug: laminarforge-dev-pricing-api
- baseURL: https://lf-security-utils.laminarforge.dev
  baseurl_source: declared
  description: LaminarForge Security Utils is a cryptography and security utility API. Compute hashes with MD5, SHA-1, SHA-256, SHA-384, SHA-512, BLAKE2 and CRC32; create and verify HMAC signatures; encode and decod
  name: LaminarForge Security Utils API
  slug: laminarforge-dev-security-utils-api
- baseURL: https://lf-text-utils.laminarforge.dev
  baseurl_source: declared
  description: LaminarForge Text Utils is a utility API for text analysis and generation. Count words, characters, sentences, lines and paragraphs; detect the language of a block of text across many languages; gener
  name: LaminarForge Text Utils API
  slug: laminarforge-dev-text-utils-api
- baseURL: https://lf-validation-utils.laminarforge.dev
  baseurl_source: declared
  description: LaminarForge Validation Utils is a comprehensive validation utility API covering email address syntax, phone numbers, URLs, UUIDs, IPv4 and IPv6 addresses, bank identification numbers (BIN), IBAN, VAT
  name: LaminarForge Validation Utils API
  slug: laminarforge-dev-validation-utils-api
- baseURL: https://lf-vps-browser.laminarforge.dev
  baseurl_source: declared
  description: LaminarForge VPS Browser is a browser-automation and rendering utility API. Capture web screenshots of any URL; convert HTML to PDF; extract readable text and content from web pages; generate determin
  name: LaminarForge VPS Browser API
  slug: laminarforge-dev-vps-browser-api
- baseURL: https://lf-web-intel.laminarforge.dev
  baseurl_source: declared
  description: LaminarForge Web Intel is a web intelligence and OSINT utility API. Look up WHOIS registration data for domains; resolve A, AAAA, MX, CNAME, NS, TXT, SPF and CAA DNS records; check SSL certificate det
  name: LaminarForge Web Intel API
  slug: laminarforge-dev-web-intel-api
artifact_total: 25
asyncapis:
- description: ''
  name: Laminarforge Dev Webhooks
  slug: laminarforge-dev-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/laminarforge-dev/plans/laminarforge-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/laminarforge-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/laminarforge-dev/conventions/laminarforge-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/laminarforge-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/laminarforge-dev/conventions/laminarforge-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/laminarforge-dev-conventions.yml
- group: start
  title: Sign Up
  type: SignUp
  url: https://laminarforge.dev/register
- group: auth
  title: Trust Center
  type: TrustCenter
  url: https://laminarforge.dev/trust
- group: other
  title: Eligibility
  type: Eligibility
  url: https://laminarforge.dev/eligibility
- group: docs
  title: AI Preferences
  type: AIPreferences
  url: https://laminarforge.dev/ai-preferences
- group: commercial
  title: Data License
  type: DataLicense
  url: https://laminarforge.dev/data-license
- group: operate
  title: ChangeLog
  type: ChangeLog
  url: https://laminarforge.dev/changelog
- group: operate
  title: StatusPage
  type: StatusPage
  url: https://laminarforge.dev/status
- group: operate
  title: Deprecation
  type: Deprecation
  url: https://laminarforge.dev/deprecation
- group: auth
  title: Security
  type: Security
  url: https://laminarforge.dev/security
- group: design
  title: Webhooks
  type: Webhooks
  url: https://laminarforge.dev/webhooks
- group: operate
  title: RoadMap
  type: RoadMap
  url: https://laminarforge.dev/roadmap
- group: operate
  title: DeprecationSchedule
  type: DeprecationSchedule
  url: https://laminarforge.dev/deprecation-schedule
- group: operate
  title: SLA
  type: SLA
  url: https://laminarforge.dev/sla.yml
- group: start
  title: DeveloperPortal
  type: DeveloperPortal
  url: https://laminarforge.dev/docs/developer-portal
- group: docs
  title: APIReference
  type: APIReference
  url: https://laminarforge.dev/docs/api-reference
- group: start
  title: GettingStarted
  type: GettingStarted
  url: https://laminarforge.dev/docs/quickstart
- group: auth
  title: Authentication
  type: Authentication
  url: https://laminarforge.dev/docs/authentication
- group: build
  title: SDKs
  type: SDK
  url: https://laminarforge.dev/sdks
- group: build
  title: SDK TypeScript
  type: SDK
  url: https://laminarforge.dev/sdks/typescript
- group: build
  title: SDK Python
  type: SDK
  url: https://laminarforge.dev/sdks/python
- group: build
  title: SDK Node.js
  type: SDK
  url: https://laminarforge.dev/sdks/node
- group: build
  title: CLI
  type: CLI
  url: https://laminarforge.dev/cli
- group: start
  title: Console
  type: Console
  url: https://laminarforge.dev/console
- group: build
  title: Postman
  type: Postman
  url: https://laminarforge.dev/postman.json
- group: agent
  title: AgentSkill
  type: AgentSkill
  url: https://laminarforge.dev/docs/agent-skill
- group: agent
  title: MCP Server
  type: MCP
  url: https://laminarforge.dev/.well-known/mcp.json
- group: other
  title: Agent Card
  type: AgentCard
  url: https://laminarforge.dev/.well-known/agent.json
- group: start
  title: Onboarding Descriptor
  type: OnboardingDescriptor
  url: https://laminarforge.dev/docs/agent-onboarding.json
- group: other
  title: Dry Run Mode
  type: DryRun
  url: https://laminarforge.dev/docs/dry-run
- group: other
  title: API Catalog
  type: ApiCatalog
  url: https://laminarforge.dev/.well-known/api-catalog
- group: operate
  title: Rate Limit Signal
  type: RateLimitSignal
  url: https://laminarforge.dev/docs/rate-limits
- group: other
  title: Reversibility
  type: Reversibility
  url: https://laminarforge.dev/reversibility.json
- group: design
  title: Pagination
  type: Pagination
  url: https://laminarforge.dev/docs/pagination
- group: auth
  title: ''
  type: Compliance
  url: https://laminarforge.dev/compliance
- group: auth
  href: https://artifacts.apis.io/laminarforge-dev/security/laminarforge-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/laminarforge-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/laminarforge-dev/security/laminarforge-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/laminarforge-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/laminarforge-dev/security/laminarforge-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/laminarforge-dev-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/laminarforge-dev/json-ld/laminarforge-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/laminarforge-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/laminarforge-dev/data-model/laminarforge-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/laminarforge-dev-data-model.yml
- group: agent
  href: https://artifacts.apis.io/laminarforge-dev/agentic-access/laminarforge-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/laminarforge-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/laminarforge-dev/rules/laminarforge-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/laminarforge-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/laminarforge-dev/vocabulary/laminarforge-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/laminarforge-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/laminarforge-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/laminarforge-dev/asyncapi/laminarforge-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/laminarforge-dev-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/laminarforge-dev/authentication/laminarforge-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/laminarforge-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/laminarforge-dev/errors/laminarforge-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/laminarforge-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/laminarforge-dev/conformance/laminarforge-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/laminarforge-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/laminarforge-dev/llms/laminarforge-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laminarforge-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/laminarforge-dev/well-known/laminarforge-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/laminarforge-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/laminarforge-dev/hosts/laminarforge-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/laminarforge-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/laminarforge-dev/vendors/laminarforge-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/laminarforge-dev-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/laminarforge
- group: start
  title: ''
  type: GettingStarted
  url: https://lf-format-utils.laminarforge.dev/v1/register
- group: docs
  title: ''
  type: APIReference
  url: https://laminarforge.dev/docs
- group: auth
  href: https://artifacts.apis.io/laminarforge-dev/security/laminarforge-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laminarforge-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://laminarforge.dev
- group: docs
  title: ''
  type: Documentation
  url: https://laminarforge.dev/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://laminarforge.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://laminarforge.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://laminarforge.dev/privacy
- group: company
  title: ''
  type: Blog
  url: https://laminarforge.dev/blog
- group: operate
  title: ''
  type: Support
  url: https://laminarforge.dev/support
- group: start
  title: ''
  type: SignUp
  url: https://laminarforge.dev/signup
- group: other
  title: APIs.json (provider-hosted)
  type: APIsJSON
  url: https://laminarforge.dev/apis.json
- group: other
  title: APIs.yml (provider-hosted)
  type: APIsJSON
  url: https://laminarforge.dev/apis.yml
- group: other
  title: Governance Overlay (provider-hosted)
  type: Overlay
  url: https://laminarforge.dev/overlay.json
- group: design
  title: Conformance Declaration (provider-hosted)
  type: Conformance
  url: https://laminarforge.dev/conformance/declaration.json
- group: design
  title: Vocabulary (provider-hosted)
  type: Vocabulary
  url: https://laminarforge.dev/vocabulary.json
created: '2026-11-05'
description: LaminarForge runs an API marketplace of production-ready utility APIs, each served from its own Cloudflare Worker, covering format conversion, text processing, validation, security, web intelligence and OSINT, business data, image utilities, agent tools and a headless VPS browser, plus a shared platform API for keys, usage, balance and pricing. Access is either a free API key (100 calls per day, onboarding at /v1/register) or anonymous x402 pay-per-call settled in USDC on Base, with no account. LaminarForge publishes its own APIs.json, per-worker and consolidated OpenAPI, an OpenAPI Overlay, a conformance declaration and a vocabulary.
image: https://laminarforge.dev/images/og-image.jpg
json_schemas:
- name: X402PriceTable
  property_count: 5
  slug: laminarforge-dev-x402-price-table
jsonld:
- class_count: 5
  name: Laminarforge Dev Context
  property_count: 23
  slug: laminarforge-dev-context
layout: provider
modified: '2026-12-06'
name: LaminarForge
nav: Providers
network: true
overview: 'LaminarForge publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Format Utils API, Platform API, Agent Tools API, and 8 more. Tagged areas include API Marketplace, Utilities, Developer Tools, Integration, and Cloud Services.


  The LaminarForge catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LaminarForge''s developer surface includes signup flow, changelog, API reference, getting-started guide, authentication, SDKs, CLI, and 64 more developer resources.'
plans:
- name: LaminarForge Plans Pricing
  plan_count: 6
  slug: laminarforge-dev-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: LaminarForge API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 6
  slug: laminarforge-dev-rules
score:
  band: exemplar
  composite: 76.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 13.2
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 74.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.0
  coverage:
    artifact_dirs: 31
    catalog_earned: 78.2
    catalog_earned_first_party: 12.0
    catalog_gap: 36.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 34.1
    contract_quality: 72.0
    developer_ergonomics: 94.8
    discoverability: 85.7
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 76.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/laminarforge-dev/laminarforge-dev-2026-12-08T223855.png
security:
- kind: authentication
  name: LaminarForge Authentication
  slug: laminarforge-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LaminarForge Domain Security
  slug: laminarforge-dev-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: LaminarForge Vulnerability Disclosure
  slug: laminarforge-dev-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: LaminarForge Trust Center
  slug: laminarforge-dev-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: laminarforge-dev-calculate-business-days
  slug: laminarforge-dev-calculate-business-days
  url: https://artifacts.apis.io/laminarforge-dev/skills/laminarforge-dev-calculate-business-days.md
- name: laminarforge-dev-create-api-key
  slug: laminarforge-dev-create-api-key
  url: https://artifacts.apis.io/laminarforge-dev/skills/laminarforge-dev-create-api-key.md
- name: laminarforge-dev-extract-and-structure-web-content
  slug: laminarforge-dev-extract-and-structure-web-content
  url: https://artifacts.apis.io/laminarforge-dev/skills/laminarforge-dev-extract-and-structure-web-content.md
- name: laminarforge-dev-text-utils-analyze
  slug: laminarforge-dev-text-utils-analyze
  url: https://artifacts.apis.io/laminarforge-dev/skills/laminarforge-dev-text-utils-analyze.md
slug: laminarforge-dev
tags:
- API Marketplace
- Utilities
- Developer Tools
- Integration
- Cloud Services
website: https://laminarforge.dev
---
