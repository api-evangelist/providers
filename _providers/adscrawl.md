---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 3
  name: AdsCrawl Agentic Access
  operation_count: 15
  slug: adscrawl-agentic-access
  summary_line: 15 operations · 10 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.adscrawl.net
  baseurl_source: declared
  description: Synchronous rendered content, screenshots, and structured extraction.
  name: AdsCrawl Browser tasks API
  phrasing_intents:
  - id: renderHtml
    intent: Render a web page as HTML or Markdown
    question: How do I get the fully rendered HTML of a public web page?
  - id: captureScreenshot
    intent: Capture a page or element as a PNG
    question: How do I take a screenshot of a whole web page?
  - id: extractSpa
    intent: Extract structured data from a web page
    question: How do I pull structured data out of a JavaScript-heavy page?
  - id: listExtractionTemplates
    intent: List available extraction templates
    question: What extraction templates are available for single-page apps?
  phrasing_ops: 4
  slug: adscrawl-browser-tasks-api
- baseURL: https://api.adscrawl.net
  baseurl_source: declared
  description: Persistent profiles and browser lifecycle. Starting requires a paid plan.
  name: AdsCrawl Cloud browsers API
  phrasing_intents:
  - id: listCloudBrowsers
    intent: List saved cloud browser profiles
    question: Which saved browser profiles do I have?
  - id: createCloudBrowser
    intent: Save a cloud browser profile
    question: How do I save a browser profile without starting it?
  - id: launchCloudBrowser
    intent: Create and start a browser profile
    question: How do I start a browser profile with my own proxy?
  - id: getCloudBrowser
    intent: Read a saved browser profile
    question: What are the saved settings and runtime state of a profile?
  - id: startCloudBrowser
    intent: Start a saved browser profile
    question: How do I start a saved browser profile with a proxy?
  - id: stopCloudBrowser
    intent: Stop a running browser profile
    question: How do I stop a browser without deleting its profile?
  phrasing_ops: 6
  slug: adscrawl-cloud-browsers-api
- baseURL: https://api.adscrawl.net
  baseurl_source: declared
  description: Temporary browser sessions and scoped connection tokens.
  name: AdsCrawl Remote CDP API
  phrasing_intents:
  - id: createCdpSession
    intent: Create a temporary browser session
    question: How do I get a Playwright connectOverCDP URL for a new session?
  - id: listCdpSessions
    intent: List temporary CDP sessions
    question: Which temporary browser sessions does my API key have open?
  - id: deleteCdpSession
    intent: Terminate a temporary session
    question: How do I close a temporary CDP session I no longer need?
  - id: getCdpDiscovery
    intent: Get Chrome DevTools Protocol discovery
    question: Where do I find the WebSocket URL for a temporary session's DevTools Protocol?
  - id: createLiveControlToken
    intent: Issue a live-control token for a session
    question: How do I get a live-control WebSocket URL for a temporary session?
  phrasing_ops: 5
  slug: adscrawl-remote-cdp-api
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/adscrawl/finops/adscrawl-finops.yml
  title: ''
  type: FinOps
  url: finops/adscrawl-finops.yml
- group: build
  href: https://artifacts.apis.io/adscrawl/integrations/adscrawl-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/adscrawl-integration-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://www.adscrawl.net/support/
- group: agent
  href: https://artifacts.apis.io/adscrawl/agentic-access/adscrawl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adscrawl-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/adscrawl/plans/adscrawl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adscrawl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/adscrawl/rules/adscrawl-rules.yml
  title: ''
  type: Spectral
  url: rules/adscrawl-rules.yml
- group: design
  href: https://artifacts.apis.io/adscrawl/json-ld/adscrawl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adscrawl-context.jsonld
- group: design
  href: https://artifacts.apis.io/adscrawl/vocabulary/adscrawl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adscrawl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/adscrawl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adscrawl/data-model/adscrawl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adscrawl-data-model.yml
- group: design
  href: https://artifacts.apis.io/adscrawl/conventions/adscrawl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adscrawl-conventions.yml
- group: auth
  href: https://artifacts.apis.io/adscrawl/authentication/adscrawl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adscrawl-authentication.yml
- group: design
  href: https://artifacts.apis.io/adscrawl/errors/adscrawl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adscrawl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adscrawl/conformance/adscrawl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adscrawl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adscrawl/llms/adscrawl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adscrawl-llms.txt
- group: other
  href: https://artifacts.apis.io/adscrawl/a2a/adscrawl-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/adscrawl-a2a.yml
- group: agent
  href: https://artifacts.apis.io/adscrawl/well-known/adscrawl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adscrawl-well-known.yml
- group: other
  href: https://artifacts.apis.io/adscrawl/hosts/adscrawl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adscrawl-hosts.yml
- group: other
  href: https://artifacts.apis.io/adscrawl/vendors/adscrawl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adscrawl-vendors.yml
- group: build
  href: https://artifacts.apis.io/adscrawl/packages/adscrawl-packages.yml
  title: ''
  type: SDKs
  url: packages/adscrawl-packages.yml
- group: build
  href: https://artifacts.apis.io/adscrawl/packages/adscrawl-packages.yml
  title: ''
  type: Packages
  url: packages/adscrawl-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adscrawl.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adscrawl.net/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.adscrawl.net/pricing
- group: start
  title: ''
  type: Login
  url: https://www.adscrawl.net/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AdsCrawl
- group: company
  title: ''
  type: Blog
  url: https://blog.adscrawl.net/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.adscrawl.net/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.adscrawl.net/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.adscrawl.net/docs/
- group: auth
  href: https://artifacts.apis.io/adscrawl/security/adscrawl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adscrawl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.adscrawl.net/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.adscrawl.net
- group: commercial
  href: https://artifacts.apis.io/adscrawl/terms/adscrawl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adscrawl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adscrawl/privacy/adscrawl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adscrawl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adscrawl/eligibility/adscrawl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adscrawl-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/adscrawl/data-license/adscrawl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adscrawl-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adscrawl/adscrawl-harness
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adscrawl/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adscrawl/adscrawl-codex
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adscrawl/adscrawl-cursor-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.adscrawl.net/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.adscrawl.net/.well-known/skills/index.json
created: '2026-10-02'
description: AdsCrawl offers a comprehensive Browser Automation API enabling developers to run full browsers such as Playwright, Puppeteer, or Chrome DevTools Protocol with residential proxy routing. It supports dynamic page rendering, screenshot capture, HTML extraction, and structured data scraping, catering to e‑commerce monitoring, SEO analysis, content aggregation, and other web‑data use cases. The service emphasizes real‑browser fidelity, scalable proxy infrastructure, and reliable data collection across authenticated sessions and complex sites.
finops:
- has_sources: true
  method: derived
  name: AdsCrawl Finops
  primary_unit: subscription
  service_category: ''
  slug: adscrawl-finops
  template: false
image: https://www.adscrawl.net/logo.svg
json_schemas:
- name: BrowserSettings
  property_count: 11
  slug: adscrawl-browser-settings
- name: CloudBrowser
  property_count: 11
  slug: adscrawl-cloud-browser
- name: CloudLaunchRequest
  property_count: 5
  slug: adscrawl-cloud-launch-request
- name: CloudStartRequest
  property_count: 5
  slug: adscrawl-cloud-start-request
- name: ExtractionTemplate
  property_count: 11
  slug: adscrawl-extraction-template
- name: SpaRequest
  property_count: 22
  slug: adscrawl-spa-request
jsonld:
- class_count: 16
  name: Adscrawl Context
  property_count: 87
  slug: adscrawl-context
layout: provider
modified: '2026-10-02'
name: AdsCrawl
nav: Providers
network: true
overview: 'AdsCrawl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Browser tasks API, Cloud browsers API, and Remote CDP API. Tagged areas include Company, Browser Automation, Web Data Extraction, Playwright, and Puppeteer.


  The AdsCrawl catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AdsCrawl''s developer surface includes support, authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 36 more developer resources.'
plans:
- name: AdsCrawl Plans Pricing
  plan_count: 4
  slug: adscrawl-plans-pricing
- name: AdsCrawl Price Estimates
  plan_count: 0
  slug: adscrawl-price-estimates
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: AdsCrawl API Rules
  rule_count: 15
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 1
  slug: adscrawl-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.05
  coverage:
    artifact_dirs: 37
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 75.0
      derived: 0
      marker_coverage: 75.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adscrawl/adscrawl-2026-10-11T092842.png
security:
- kind: authentication
  name: AdsCrawl Authentication
  slug: adscrawl-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AdsCrawl Domain Security
  slug: adscrawl-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: adscrawl-create-and-launch-cloud-browser
  slug: adscrawl-create-and-launch-cloud-browser
  url: https://artifacts.apis.io/adscrawl/skills/adscrawl-create-and-launch-cloud-browser.md
- name: adscrawl-remote-cdp-session-workflow
  slug: adscrawl-remote-cdp-session-workflow
  url: https://artifacts.apis.io/adscrawl/skills/adscrawl-remote-cdp-session-workflow.md
slug: adscrawl
tags:
- Company
- Browser Automation
- Web Data Extraction
- Playwright
- Puppeteer
- Chrome DevTools Protocol
website: https://www.adscrawl.net/
---
