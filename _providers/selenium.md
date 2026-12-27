---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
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
    cli: half
    consent_identity: signal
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
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Selenium Agentic Access
  operation_count: 13
  slug: selenium-agentic-access
  summary_line: 13 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: WebDriver is a browser automation framework that accepts commands and sends them to a browser. It is implemented through a browser-specific driver that sends commands to a browser and retrieves result
  name: Selenium WebDriver
  slug: selenium-webdriver
- description: Selenium Grid allows you to run test cases in different machines across different platforms. It enables the execution of test scripts on remote machines by routing commands to remote web browser insta
  name: Selenium Grid
  slug: selenium-grid
- baseURL: http://localhost:4444
  baseurl_source: declared
  description: Cookie management
  name: Selenium Cookies API
  slug: selenium-cookies-api
- baseURL: http://localhost:4444
  baseurl_source: declared
  description: Element discovery and interaction
  name: Selenium Elements API
  slug: selenium-elements-api
- baseURL: http://localhost:4444
  baseurl_source: declared
  description: Page navigation and metadata
  name: Selenium Navigation API
  slug: selenium-navigation-api
- baseURL: http://localhost:4444
  baseurl_source: declared
  description: Execute JavaScript in the page context
  name: Selenium Script API
  slug: selenium-script-api
- baseURL: http://localhost:4444
  baseurl_source: declared
  description: Session lifecycle
  name: Selenium Session API
  slug: selenium-session-api
- baseURL: http://localhost:4444
  baseurl_source: declared
  description: Remote end readiness
  name: Selenium Status API
  slug: selenium-status-api
artifact_total: 26
asyncapis:
- description: ''
  name: Selenium Bidi Events
  slug: selenium-bidi-events
collections:
- collection_type: open
  name: Selenium WebDriver (W3C Wire Protocol) Cookies API
  slug: open-selenium-cookies-api
- collection_type: open
  name: Selenium WebDriver (W3C Wire Protocol) Cookies Elements API
  slug: open-selenium-elements-api
- collection_type: open
  name: Selenium WebDriver (W3C Wire Protocol) Cookies Navigation API
  slug: open-selenium-navigation-api
- collection_type: open
  name: Selenium WebDriver (W3C Wire Protocol) Cookies Script API
  slug: open-selenium-script-api
- collection_type: open
  name: Selenium WebDriver (W3C Wire Protocol) Cookies Session API
  slug: open-selenium-session-api
- collection_type: open
  name: Selenium WebDriver (W3C Wire Protocol) Cookies Status API
  slug: open-selenium-status-api
- collection_type: open
  name: Selenium WebDriver (W3C Wire Protocol)
  slug: open-selenium
common:
- group: commercial
  href: https://artifacts.apis.io/selenium/finops/selenium-finops.yml
  title: ''
  type: FinOps
  url: finops/selenium-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.selenium.dev/
- group: agent
  href: https://artifacts.apis.io/selenium/agentic-access/selenium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/selenium-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/selenium/security/selenium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selenium-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SeleniumHQ
- group: company
  title: ''
  type: Blog
  url: https://www.selenium.dev/blog/
- group: other
  title: ''
  type: Downloads
  url: https://www.selenium.dev/downloads/
- group: operate
  title: ''
  type: Support
  url: https://www.selenium.dev/support/
- group: other
  title: ''
  type: Ecosystem
  url: https://www.selenium.dev/ecosystem/
- group: other
  title: ''
  type: Sponsor
  url: https://www.selenium.dev/sponsors/
- group: other
  title: ''
  type: History
  url: https://www.selenium.dev/history/
- group: build
  title: ''
  type: Integrations
  url: https://www.selenium.dev/ecosystem/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.selenium.dev/documentation/
- group: docs
  title: ''
  type: Documentation
  url: https://www.selenium.dev/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://www.selenium.dev/selenium/docs/api/java/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.selenium.dev/documentation/webdriver/getting_started/
- group: agent
  href: https://artifacts.apis.io/selenium/llms/selenium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/selenium-llms.txt
- group: build
  href: https://artifacts.apis.io/selenium/packages/selenium-packages.yml
  title: ''
  type: Packages
  url: packages/selenium-packages.yml
- group: build
  href: https://artifacts.apis.io/selenium/packages/selenium-packages.yml
  title: ''
  type: SDKs
  url: packages/selenium-packages.yml
- group: build
  href: https://artifacts.apis.io/selenium/cli/selenium-cli.yml
  title: ''
  type: CLI
  url: cli/selenium-cli.yml
- group: docs
  href: https://artifacts.apis.io/selenium/graphql/selenium-grid.graphql
  title: ''
  type: GraphQL
  url: graphql/selenium-grid.graphql
- group: auth
  href: https://artifacts.apis.io/selenium/authentication/selenium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/selenium-authentication.yml
- group: design
  href: https://artifacts.apis.io/selenium/conventions/selenium-conventions.yml
  title: ''
  type: Conventions
  url: conventions/selenium-conventions.yml
- group: design
  href: https://artifacts.apis.io/selenium/errors/selenium-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/selenium-problem-types.yml
- group: design
  href: https://artifacts.apis.io/selenium/data-model/selenium-data-model.yml
  title: ''
  type: DataModel
  url: data-model/selenium-data-model.yml
- group: design
  href: https://artifacts.apis.io/selenium/conformance/selenium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/selenium-conformance.yml
- group: design
  href: https://artifacts.apis.io/selenium/lifecycle/selenium-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/selenium-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/selenium/lifecycle/selenium-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/selenium-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/selenium/changelog/selenium-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/selenium-changelog.yml
- group: build
  href: https://artifacts.apis.io/selenium/mcp/selenium-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/selenium-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/selenium/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/selenium/asyncapi/selenium-bidi-events.yml
  title: ''
  type: EventCatalog
  url: asyncapi/selenium-bidi-events.yml
- group: agent
  href: https://artifacts.apis.io/selenium/well-known/selenium-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/selenium-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/selenium/plans/selenium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/selenium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/selenium/rate-limits/selenium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/selenium-rate-limits.yml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/SeleniumHQ/selenium/releases
- group: other
  title: ''
  type: Governance
  url: https://www.selenium.dev/project/governance/
- group: commercial
  title: ''
  type: License
  url: https://www.selenium.dev/documentation/about/copyright/
- group: commercial
  href: https://artifacts.apis.io/selenium/data-license/selenium-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/selenium-data-license.yml
created: '2024-01-01'
description: 'Selenium is the open-source browser automation project behind the W3C WebDriver and WebDriver BiDi standards. It drives real browsers through a vendor-neutral, standardised HTTP wire protocol that the browser vendors implement themselves, with official language bindings for Java, Python, C#, Ruby and JavaScript, all released in lockstep. The suite covers WebDriver (the browser-control protocol), Selenium Grid (distributed, parallel execution across machines and platforms), Selenium Manager (a Rust CLI that resolves and downloads matching browser drivers automatically) and Selenium IDE (record and playback). Selenium is self-hosted software rather than a service: there is no vendor-operated API host, no account and no pricing — the remote end runs on infrastructure the consumer owns, at a documented default of http://localhost:4444, under Apache-2.0 and the stewardship of the Software Freedom Conservancy.'
finops:
- has_sources: true
  method: derived
  name: Selenium Finops
  primary_unit: ''
  service_category: ''
  slug: selenium-finops
  template: true
image: https://www.selenium.dev/images/selenium-logo.svg
layout: provider
modified: '2026-08-26'
name: Selenium
nav: Providers
network: true
overview: 'Selenium publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Cookies API, Elements API, Navigation API, and 5 more. Tagged areas include Automation, Browser, End-to-End Testing, Quality Assurance, and Testing.


  The Selenium catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Selenium''s developer surface includes engineering blog, support, documentation, API reference, getting-started guide, CLI, authentication, and 32 more developer resources.'
plans:
- name: Selenium Plans Pricing
  plan_count: 0
  slug: selenium-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Selenium Rate Limits
  slug: selenium-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Selenium API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: selenium-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.13
  coverage:
    artifact_dirs: 36
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 2.1
    contract_governance: 31.8
    contract_quality: 46.3
    developer_ergonomics: 73.8
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/selenium/selenium-2026-06-20T193639.png
security:
- kind: authentication
  name: Selenium Authentication
  slug: selenium-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Selenium Domain Security
  slug: selenium-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: selenium-check-grid-capacity
  slug: selenium-check-grid-capacity
  url: https://artifacts.apis.io/selenium/skills/selenium-check-grid-capacity.md
- name: selenium-drive-a-browser-session
  slug: selenium-drive-a-browser-session
  url: https://artifacts.apis.io/selenium/skills/selenium-drive-a-browser-session.md
- name: selenium-read-page-state
  slug: selenium-read-page-state
  url: https://artifacts.apis.io/selenium/skills/selenium-read-page-state.md
slug: selenium
tags:
- Automation
- Browser
- End-to-End Testing
- Quality Assurance
- Testing
- WebDriver
website: https://www.selenium.dev/
---
