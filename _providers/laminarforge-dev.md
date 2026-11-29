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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: LaminarForge API Agentic Access
  operation_count: 212
  slug: laminarforge-dev-agentic-access
  summary_line: 212 operations · 36 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: lf-format-utils — JSON/CSV/XML/YAML converters, case, slug, base64, date, color, roman, cron
  name: LaminarForge API Format Utils API
  slug: laminarforge-dev-format-utils-api
- description: Shared platform endpoints — health, keys, usage, billing (available on both workers)
  name: LaminarForge API Platform API
  slug: laminarforge-dev-platform-api
- description: lf-agent-tools — Web content extraction, link verification, schema generation, tool validation, structured parsing, geo utilities, safety checks
  name: LaminarForge API Agent Tools API
  slug: laminarforge-dev-agent-tools-api
- description: lf-business-utils — Country info, timezone, calendar, sales tax, VAT, loan, holiday, currency, salary
  name: LaminarForge API Business Utils API
  slug: laminarforge-dev-business-utils-api
- description: lf-image-utils — QR/barcode generation, EXIF, color analysis, image info, format detection, ASCII art, grayscale, compression
  name: LaminarForge API Image Utils API
  slug: laminarforge-dev-image-utils-api
- description: Per-call pricing for the x402 pay-per-call rail.
  name: LaminarForge API Pricing API
  slug: laminarforge-dev-pricing-api
- description: lf-security-utils — hash, HMAC, JWT, token gen, OTP, password, AES, RSA
  name: LaminarForge API Security Utils API
  slug: laminarforge-dev-security-utils-api
- description: lf-text-utils — word count, language detect, UUID, password, names, lorem ipsum
  name: LaminarForge API Text Utils API
  slug: laminarforge-dev-text-utils-api
- description: lf-validation-utils — email, phone, URL, UUID, BIN, IBAN, VAT validation
  name: LaminarForge API Validation Utils API
  slug: laminarforge-dev-validation-utils-api
- description: 'lf-vps-browser — Browser-based: screenshots, PDF from HTML, content extraction, LLM safety, cache keys, tool orchestration, knowledge base Q&A'
  name: LaminarForge API VPS Browser API
  slug: laminarforge-dev-vps-browser-api
- description: lf-web-intel — WHOIS, DNS, SSL, geoip, HTTP headers, redirects, user-agent, URL tools
  name: LaminarForge API Web Intel API
  slug: laminarforge-dev-web-intel-api
artifact_total: 22
asyncapis:
- description: ''
  name: Laminarforge Dev Webhooks
  slug: laminarforge-dev-webhooks
common:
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
created: '2026-11-05'
description: LaminarForge provides a unified API marketplace offering over 175 production‑ready utility APIs across categories such as format conversion, validation, security, and web intelligence. Developers can access all services with a single API key under a pay‑per‑request pricing model. The platform aims to simplify integration by consolidating diverse functionalities into one endpoint, supporting rapid development and scaling.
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
modified: '2026-11-05'
name: LaminarForge API
nav: Providers
network: true
overview: 'LaminarForge API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Format Utils API, Platform API, Agent Tools API, and 8 more. Tagged areas include API Marketplace, Utilities, Developer Tools, Integration, and Cloud Services.


  The LaminarForge API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LaminarForge API''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, engineering blog, support, and 19 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: LaminarForge API API Rules
  rule_count: 50
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 8
  slug: laminarforge-dev-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 13.2
      score: 15.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.87
  coverage:
    artifact_dirs: 26
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 49.4
    discoverability: 64.3
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: LaminarForge API Authentication
  slug: laminarforge-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LaminarForge API Domain Security
  slug: laminarforge-dev-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: laminarforge-dev-calculate-business-days
  slug: laminarforge-dev-calculate-business-days
- name: laminarforge-dev-create-api-key
  slug: laminarforge-dev-create-api-key
- name: laminarforge-dev-extract-and-structure-web-content
  slug: laminarforge-dev-extract-and-structure-web-content
- name: laminarforge-dev-text-utils-analyze
  slug: laminarforge-dev-text-utils-analyze
slug: laminarforge-dev
tags:
- API Marketplace
- Utilities
- Developer Tools
- Integration
- Cloud Services
website: https://laminarforge.dev
---
