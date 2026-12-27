---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: _done Agentic Access
  operation_count: 20
  slug: done-agentic-access
  summary_line: 20 operations · 20 acting
api_count: 26
apis:
- description: Single-page agent-native catalog of the 27 _done pay-per-call utility APIs. Publishes a real llms.txt, a robots.txt, a sitemap.xml and an x402 resource manifest at /.well-known/x402.json listing every
  name: _done Catalog
  slug: done-catalog
- baseURL: https://asn-lookup.underscoredone.com
  baseurl_source: declared
  description: The asn lookup API from _done — 1 operation(s) for asn lookup.
  name: _done asn lookup API
  slug: done-asn-lookup-api
- baseURL: https://cpi-report-us.underscoredone.com
  baseurl_source: declared
  description: The data API from _done — 1 operation(s) for data.
  name: _done Data API
  slug: done-data-api
- baseURL: https://directory-submission-lite.underscoredone.com
  baseurl_source: declared
  description: The directory submission API from _done — 2 operation(s) for directory submission.
  name: _done directory submission API
  slug: done-directory-submission-api
- baseURL: https://dmarc-lookup.underscoredone.com
  baseurl_source: declared
  description: The dmarc API from _done — 1 operation(s) for dmarc.
  name: _done Dmarc API
  slug: done-dmarc-api
- baseURL: https://ens-resolver.underscoredone.com
  baseurl_source: declared
  description: The ens API from _done — 1 operation(s) for ens.
  name: _done Ens API
  slug: done-ens-api
- baseURL: https://hackernews-data.underscoredone.com
  baseurl_source: declared
  description: The hacker news API from _done — 1 operation(s) for hacker news.
  name: _done hacker news API
  slug: done-hacker-news-api
- baseURL: https://curl-http-request.underscoredone.com
  baseurl_source: declared
  description: The http request API from _done — 1 operation(s) for http request.
  name: _done http request API
  slug: done-http-request-api
- baseURL: https://json-suite.underscoredone.com
  baseurl_source: declared
  description: The json API from _done — 1 operation(s) for json.
  name: _done JSON API
  slug: done-json-api
- baseURL: https://leetspeak-translator.underscoredone.com
  baseurl_source: declared
  description: The leetspeak API from _done — 1 operation(s) for leetspeak.
  name: _done Leetspeak API
  slug: done-leetspeak-api
- baseURL: https://mortgage-amortization.underscoredone.com
  baseurl_source: declared
  description: The mortgage calculator API from _done — 1 operation(s) for mortgage calculator.
  name: _done mortgage calculator API
  slug: done-mortgage-calculator-api
- baseURL: https://ocr.underscoredone.com
  baseurl_source: declared
  description: The ocr API from _done — 1 operation(s) for ocr.
  name: _done Ocr API
  slug: done-ocr-api
- baseURL: https://port-scanner.underscoredone.com
  baseurl_source: declared
  description: The port scanner API from _done — 1 operation(s) for port scanner.
  name: _done port scanner API
  slug: done-port-scanner-api
- baseURL: https://qr-code-generator.underscoredone.com
  baseurl_source: declared
  description: The qr code API from _done — 1 operation(s) for qr code.
  name: _done qr code API
  slug: done-qr-code-api
- baseURL: https://seo-data-extractor.underscoredone.com
  baseurl_source: declared
  description: The seo API from _done — 1 operation(s) for seo.
  name: _done Seo API
  slug: done-seo-api
- baseURL: https://hash-hmac.underscoredone.com
  baseurl_source: declared
  description: The sha256 hash API from _done — 1 operation(s) for sha256 hash.
  name: _done sha256 hash API
  slug: done-sha256-hash-api
- baseURL: https://shopify-ai-rank-checker.underscoredone.com
  baseurl_source: declared
  description: The shopify rank API from _done — 1 operation(s) for shopify rank.
  name: _done shopify rank API
  slug: done-shopify-rank-api
- baseURL: https://bimi-checker.underscoredone.com
  baseurl_source: declared
  description: The Validation API from _done — 1 operation(s) for validation.
  name: _done Validation API
  slug: done-validation-api
- baseURL: https://screenshots.underscoredone.com
  baseurl_source: declared
  description: The website screenshot API from _done — 1 operation(s) for website screenshot.
  name: _done website screenshot API
  slug: done-website-screenshot-api
- baseURL: https://email-verifier.underscoredone.com
  baseurl_source: declared
  description: The Network API from _done — 1 operation(s) for network.
  name: _done Network API
  slug: done-network-api
artifact_total: 58
collections:
- collection_type: open
  name: ASN Lookup
  slug: open-done-asn-lookup
- collection_type: open
  name: BIMI Checker
  slug: open-done-bimi-checker
- collection_type: open
  name: CORS Header Checker
  slug: open-done-cors-header-checker
- collection_type: open
  name: US CPI Data & Inflation Report
  slug: open-done-cpi-report-us
- collection_type: open
  name: Curl HTTP Request
  slug: open-done-curl-http-request
- collection_type: open
  name: Directory Submission Lite
  slug: open-done-directory-submission-lite
- collection_type: open
  name: Bulk DMARC Record Lookup
  slug: open-done-dmarc-lookup
- collection_type: open
  name: DNS & WHOIS Lookup
  slug: open-done-dns-whois-lookup
- collection_type: open
  name: Domain Age Checker
  slug: open-done-domain-age-checker
- collection_type: open
  name: Domain Availability Checker
  slug: open-done-domain-availability-checker
- collection_type: open
  name: ENS Resolver
  slug: open-done-ens-resolver
- collection_type: open
  name: Hacker News Data
  slug: open-done-hackernews-data
- collection_type: open
  name: Hashing, HMAC & Checksum Suite
  slug: open-done-hash-hmac
- collection_type: open
  name: HTTP Header Checker
  slug: open-done-http-header-checker
- collection_type: open
  name: HTTP Status Code Checker
  slug: open-done-http-status-checker
- collection_type: open
  name: JSON Validate, Repair, Convert, Query & Diff
  slug: open-done-json-suite
- collection_type: open
  name: Leetspeak Translator
  slug: open-done-leetspeak-translator
- collection_type: open
  name: Mortgage & Loan Amortization Calculator
  slug: open-done-mortgage-amortization
- collection_type: open
  name: OCR Text Extractor
  slug: open-done-ocr
- collection_type: open
  name: TCP Port Scanner
  slug: open-done-port-scanner
- collection_type: open
  name: Bulk QR Code Generator
  slug: open-done-qr-code-generator
- collection_type: open
  name: Screenshots
  slug: open-done-screenshots
- collection_type: open
  name: SEO Data Extractor
  slug: open-done-seo-data-extractor
- collection_type: open
  name: Shopify AI Rank Checker
  slug: open-done-shopify-ai-rank-checker
- collection_type: open
  name: Sitemap URL Extractor
  slug: open-done-sitemap-url-extractor
- collection_type: open
  name: URL Uptime Checker
  slug: open-done-url-uptime-checker
common:
- group: company
  title: ''
  type: Website
  url: https://www.underscoredone.com/
- group: other
  href: https://artifacts.apis.io/done/capabilities/done-capability-edges.yml
  title: _done Business Capability Map
  type: CapabilityMap
  url: capabilities/done-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-asn-lookup-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-asn-lookup-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-bimi-checker-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-bimi-checker-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-cors-header-checker-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-cors-header-checker-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-cpi-report-us-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-cpi-report-us-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-curl-http-request-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-curl-http-request-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-directory-submission-lite-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-directory-submission-lite-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-dmarc-lookup-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-dmarc-lookup-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-dns-whois-lookup-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-dns-whois-lookup-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-domain-age-checker-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-domain-age-checker-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-domain-availability-checker-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-domain-availability-checker-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-ens-resolver-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-ens-resolver-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-hackernews-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-hackernews-data-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-hash-hmac-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-hash-hmac-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-http-header-checker-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-http-header-checker-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-http-status-checker-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-http-status-checker-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-json-suite-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-json-suite-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-leetspeak-translator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-leetspeak-translator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-mortgage-amortization-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-mortgage-amortization-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-ocr-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-ocr-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-port-scanner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-port-scanner-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-qr-code-generator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-qr-code-generator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-screenshots-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-screenshots-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-seo-data-extractor-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-seo-data-extractor-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-shopify-ai-rank-checker-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-shopify-ai-rank-checker-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-sitemap-url-extractor-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-sitemap-url-extractor-overlay.yaml
- group: other
  href: https://artifacts.apis.io/done/overlays/done-url-uptime-checker-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/done-url-uptime-checker-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/done/mcp/done-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/done-mcp.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://underscoredone.com
- group: docs
  title: ''
  type: Documentation
  url: https://underscoredone.com
- group: docs
  title: ''
  type: APIReference
  url: https://underscoredone.com/#apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/underscoredone
- group: operate
  title: ''
  type: Support
  url: https://forms.gle/5KzuSFH7p8hHtDmz7
- group: agent
  href: https://artifacts.apis.io/done/llms/done-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/done-llms.txt
- group: agent
  href: https://artifacts.apis.io/done/well-known/done-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/done-well-known.yml
- group: auth
  href: https://artifacts.apis.io/done/authentication/done-authentication.yml
  title: ''
  type: Authentication
  url: authentication/done-authentication.yml
- group: design
  href: https://artifacts.apis.io/done/conventions/done-conventions.yml
  title: ''
  type: Conventions
  url: conventions/done-conventions.yml
- group: design
  href: https://artifacts.apis.io/done/errors/done-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/done-problem-types.yml
- group: design
  href: https://artifacts.apis.io/done/lifecycle/done-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/done-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/done/conformance/done-conformance.yml
  title: ''
  type: Conformance
  url: conformance/done-conformance.yml
- group: auth
  href: https://artifacts.apis.io/done/security/done-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/done-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/done/agentic-access/done-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/done-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/done/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/done/examples/done-examples.yml
  title: ''
  type: Examples
  url: examples/done-examples.yml
- group: design
  href: https://artifacts.apis.io/done/data-model/done-data-model.yml
  title: ''
  type: DataModel
  url: data-model/done-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/done/plans/done-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/done-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://underscoredone.com/#apis
- group: operate
  href: https://artifacts.apis.io/done/rate-limits/done-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/done-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/done/packages/done-packages.yml
  title: ''
  type: Packages
  url: packages/done-packages.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/underscoredone/x402-tools-skill
created: '2026-08-10'
description: '_done is an agent-native catalog of 27 single-purpose utility REST APIs — network and DNS lookups, domain intelligence, email-authentication checks, HTTP and SEO inspection, OCR, screenshots, hashing, JSON tooling, web3 resolution and finance calculators. There are no accounts, no signups and no API keys: every call is metered individually at $0.01 in USDC over the x402 protocol, settled on Base Mainnet or Solana Mainnet through the Coinbase CDP facilitator. Each service runs on its own subdomain, exposes a single POST operation, and publishes its own OpenAPI 3.1.0 spec annotated for AI agents with x-ai-instructions, x-guidance, x-pricing and x-402 payment metadata. Discovery is served from /.well-known/x402.json, /llms.txt, robots.txt and sitemap.xml. There is no MCP server, no A2A agent card, no SDK, no changelog, no status page and no published terms of service.'
image: https://underscoredone.com/logo.png
layout: provider
modified: '2026-08-11'
name: _done
nav: Providers
network: true
overview: '_done publishes 26 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including asn lookup API, Data API, directory submission API, and 17 more. Tagged areas include Developer Tools, Utility APIs, AI Agents, Agent-Native, and x402.


  The _done catalog on APIs.io includes 1 Spectral governance ruleset.


  _done''s developer surface includes documentation, API reference, support, authentication, code examples, pricing, and 45 more developer resources.'
plans:
- name: _done Plans Pricing
  plan_count: 1
  slug: done-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: _done Rate Limits
  slug: done-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: _done API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 3
  slug: done-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 13.2
      score: 9.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.06
  coverage:
    artifact_dirs: 27
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 66.3
    developer_ergonomics: 43.6
    discoverability: 69.6
    operational_transparency: 4.8
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 68.4
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/done/done-2026-09-02T145256.png
security:
- kind: authentication
  name: _done Authentication
  slug: done-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: _done Domain Security
  slug: done-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 6
skills:
- name: done-domain-intelligence-sweep
  slug: done-domain-intelligence-sweep
  url: https://artifacts.apis.io/done/skills/done-domain-intelligence-sweep.md
- name: done-email-deliverability-audit
  slug: done-email-deliverability-audit
  url: https://artifacts.apis.io/done/skills/done-email-deliverability-audit.md
- name: done-network-exposure-probe
  slug: done-network-exposure-probe
  url: https://artifacts.apis.io/done/skills/done-network-exposure-probe.md
- name: done-pay-a-402-call
  slug: done-pay-a-402-call
  url: https://artifacts.apis.io/done/skills/done-pay-a-402-call.md
- name: done-verify-webhook-signature
  slug: done-verify-webhook-signature
  url: https://artifacts.apis.io/done/skills/done-verify-webhook-signature.md
- name: done-web-page-audit
  slug: done-web-page-audit
  url: https://artifacts.apis.io/done/skills/done-web-page-audit.md
slug: done
tags:
- Developer Tools
- Utility APIs
- AI Agents
- Agent-Native
- x402
- Pay-per-call
- Web3
- Crypto Payments
- DNS
- Domains
- Email Security
- Network Security
- SEO
- OCR
- Data
- Fintech Calculators
website: https://www.underscoredone.com/
---
