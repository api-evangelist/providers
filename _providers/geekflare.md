---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_registry_listing: hosted
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 36.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.geekflare.com
  baseurl_source: declared
  description: The api-tool API from Geekflare — 18 operation(s) for api-tool.
  name: Geekflare API Tool API
  phrasing_intents:
  - id: metaScrape
    intent: Extract meta tags from a page
    question: Can I get a page's Open Graph and Twitter Card data without scraping the body?
  - id: webScrape
    intent: Scrape a page's content
    question: Can I scrape a page's text and images as Markdown?
  - id: dnsRecord
    intent: Look up DNS records for a domain
    question: What A, AAAA, CNAME and MX records does a domain have?
  - id: screenshot
    intent: Take a full-page screenshot of a site
    question: Can I capture a full-page screenshot of a website?
  - id: siteStatus
    intent: Check if a site is up
    question: Is a website reachable and returning a successful HTTP response?
  - id: redirectCheck
    intent: Trace a URL's redirect chain
    question: Where does a URL redirect to, and what status codes does each hop return?
  - id: brokenLink
    intent: Scan a page for broken links
    question: Which links on a page return errors?
  - id: url2Pdf
    intent: Convert a URL into a PDF
    question: Can I turn any webpage into a downloadable PDF?
  phrasing_ops: 18
  slug: geekflare-api-tool-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/geekflare/mcp/geekflare-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/geekflare-mcp.yml
- group: auth
  href: https://artifacts.apis.io/geekflare/authentication/geekflare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geekflare-authentication.yml
- group: auth
  href: https://artifacts.apis.io/geekflare/security/geekflare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geekflare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geekflare.com/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://geekflare.com/feed/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dash.geekflare.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://geekflare.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geekflare.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geekflare.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://geekflare.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://auth.geekflare.com/register?service=geekflare_api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/geekflare
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/geekflare/geekflare-api/collection/q0iiukn/geekflare
- group: operate
  title: ''
  type: StatusPage
  url: https://status.geekflare.com
- group: operate
  href: https://artifacts.apis.io/geekflare/changelog/geekflare-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/geekflare-changelog.yml
- group: auth
  href: https://artifacts.apis.io/geekflare/security/geekflare-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/geekflare-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/geekflare/security/geekflare-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/geekflare-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/geekflare/security/geekflare-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/geekflare-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/geekflare/security/geekflare-trust-center.yml
  title: ''
  type: Compliance
  url: security/geekflare-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/geekflare/llms/geekflare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geekflare-llms.txt
- group: build
  href: https://artifacts.apis.io/geekflare/packages/geekflare-packages.yml
  title: ''
  type: Packages
  url: packages/geekflare-packages.yml
- group: build
  href: https://artifacts.apis.io/geekflare/packages/geekflare-packages.yml
  title: ''
  type: SDKs
  url: packages/geekflare-packages.yml
- group: commercial
  href: https://artifacts.apis.io/geekflare/plans/geekflare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geekflare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/geekflare/rate-limits/geekflare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/geekflare-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/geekflare/errors/geekflare-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geekflare-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geekflare/lifecycle/geekflare-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/geekflare-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/geekflare/conventions/geekflare-conventions.yml
  title: ''
  type: Conventions
  url: conventions/geekflare-conventions.yml
- group: design
  href: https://artifacts.apis.io/geekflare/conformance/geekflare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geekflare-conformance.yml
- group: other
  href: https://artifacts.apis.io/geekflare/overlays/geekflare-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/geekflare-openapi-overlay.yaml
- group: start
  href: https://artifacts.apis.io/geekflare/sandbox/geekflare-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/geekflare-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/geekflare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/geekflare/terms/geekflare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/geekflare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/geekflare/privacy/geekflare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/geekflare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/geekflare/compliance/geekflare-compliance.yml
  title: ''
  type: Attestations
  url: compliance/geekflare-compliance.yml
- group: other
  href: https://artifacts.apis.io/geekflare/eligibility/geekflare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/geekflare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/geekflare/ai-preferences/geekflare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/geekflare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/geekflare/data-license/geekflare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/geekflare-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/geekflare/geekflare-skills
created: '2026-05-28'
description: 'Geekflare is an API platform for AI agents and web automation: one account and one x-api-key give access to AI-ready web scraping, web and news search with grounded answers, screenshots, PDF generation, brand data, and website/DNS/TLS/network testing — all returning structured JSON or clean Markdown, backed by an OpenAPI 3.1 contract, official Node.js and Python SDKs, and a hosted MCP server, with a permanent free tier of 500 credits per month.'
finops:
- has_sources: true
  method: derived
  name: Geekflare Finops
  primary_unit: credits
  service_category: ''
  slug: geekflare-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/geekflare.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.geekflare.com requiring an API key; 20 tools listed.
  name: Geekflare MCP Server
  slug: geekflare-mcp-server
modified: '2026-09-03'
name: Geekflare
nav: Providers
network: true
overview: 'Geekflare publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: API Tool API. Tagged areas include Development, Public APIs, Web Scraping, Search, and Screenshots.


  The Geekflare catalog on APIs.io includes 1 Spectral governance ruleset.


  Geekflare''s developer surface includes authentication, engineering blog, pricing, support, signup flow, changelog, sandbox, and 32 more developer resources.'
plans:
- name: Geekflare Plans Pricing
  plan_count: 9
  slug: geekflare-plans-pricing
- name: Geekflare Price Estimates
  plan_count: 0
  slug: geekflare-price-estimates
random_paper: 14
rate_limits:
- limit_count: 5
  name: Geekflare Rate Limits
  slug: geekflare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Geekflare API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: geekflare-rules
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.69
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 60.0
    developer_ergonomics: 64.5
    discoverability: 68.3
    operational_transparency: 64.3
  previous_composite: 65.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/geekflare/geekflare-2026-06-20T181711.png
security:
- kind: authentication
  name: Geekflare Authentication
  slug: geekflare-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Geekflare Domain Security
  slug: geekflare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Geekflare Vulnerability Disclosure
  slug: geekflare-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Geekflare Trust Center
  slug: geekflare-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: geekflare-domain-security-audit
  slug: geekflare-domain-security-audit
  url: https://artifacts.apis.io/geekflare/skills/geekflare-domain-security-audit.md
- name: geekflare-grounded-web-search
  slug: geekflare-grounded-web-search
  url: https://artifacts.apis.io/geekflare/skills/geekflare-grounded-web-search.md
- name: geekflare-site-health-audit
  slug: geekflare-site-health-audit
  url: https://artifacts.apis.io/geekflare/skills/geekflare-site-health-audit.md
- name: geekflare-web-scraping-for-rag
  slug: geekflare-web-scraping-for-rag
  url: https://artifacts.apis.io/geekflare/skills/geekflare-web-scraping-for-rag.md
slug: geekflare
tags:
- Development
- Public APIs
- Web Scraping
- Search
- Screenshots
- DNS
- Website Monitoring
- Security Testing
- AI Agents
- MCP
website: https://geekflare.com/
---
