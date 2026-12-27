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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Sauce Labs Agentic Access
  operation_count: 18
  slug: sauce-labs-agentic-access
  summary_line: 18 operations · 8 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Retrieve information about Sauce Labs supported automation environments, browser/OS combinations, and overall platform status. Useful for dynamically querying available test configurations.
  name: Sauce Labs Platform API
  slug: platform
- description: Manage Sauce Connect Proxy tunnels programmatically. The Sauce Connect API provides endpoints for listing, creating, and stopping secure tunnels that allow testing of applications on private or intern
  name: Sauce Labs Sauce Connect API
  slug: sauce-connect
- description: Upload and manage application files (APK, IPA, ZIP) and other test artifacts in the Sauce Labs file storage service. Supports uploading apps, listing stored files, and deleting files used in test runs
  name: Sauce Labs Storage API
  slug: storage
- baseURL: https://api.us-west-1.saucelabs.com
  baseurl_source: declared
  description: The Devices API from Sauce Labs — 2 operation(s) for devices.
  name: Sauce Labs Devices API
  slug: sauce-labs-devices-api
- baseURL: https://api.us-west-1.saucelabs.com
  baseurl_source: declared
  description: The Job Assets API from Sauce Labs — 1 operation(s) for job assets.
  name: Sauce Labs Job Assets API
  slug: sauce-labs-job-assets-api
- baseURL: https://api.us-west-1.saucelabs.com
  baseurl_source: declared
  description: The Jobs API from Sauce Labs — 3 operation(s) for jobs.
  name: Sauce Labs Jobs API
  slug: sauce-labs-jobs-api
- baseURL: https://api.us-west-1.saucelabs.com
  baseurl_source: declared
  description: The Platform API from Sauce Labs — 2 operation(s) for platform.
  name: Sauce Labs Platform API
  slug: sauce-labs-platform-api
- baseURL: https://api.us-west-1.saucelabs.com
  baseurl_source: declared
  description: The Sessions API from Sauce Labs — 5 operation(s) for sessions.
  name: Sauce Labs Sessions API
  slug: sauce-labs-sessions-api
- baseURL: https://api.us-west-1.saucelabs.com
  baseurl_source: declared
  description: The Users API from Sauce Labs — 1 operation(s) for users.
  name: Sauce Labs Users API
  slug: sauce-labs-users-api
artifact_total: 36
collections:
- collection_type: postman
  name: Sauce Labs Jobs Devices API
  slug: postman-sauce-labs-devices-api
- collection_type: postman
  name: Sauce Labs Jobs Devices Job Assets API
  slug: postman-sauce-labs-job-assets-api
- collection_type: postman
  name: Sauce Labs Devices Jobs API
  slug: postman-sauce-labs-jobs-api
- collection_type: postman
  name: Sauce Labs Jobs Devices Platform API
  slug: postman-sauce-labs-platform-api
- collection_type: postman
  name: Sauce Labs Jobs Devices Sessions API
  slug: postman-sauce-labs-sessions-api
- collection_type: postman
  name: Sauce Labs Jobs Devices Users API
  slug: postman-sauce-labs-users-api
- collection_type: open
  name: Sauce Labs Jobs Devices API
  slug: open-sauce-labs-devices-api
- collection_type: open
  name: Sauce Labs Jobs Devices Job Assets API
  slug: open-sauce-labs-job-assets-api
- collection_type: open
  name: Sauce Labs Devices Jobs API
  slug: open-sauce-labs-jobs-api
- collection_type: open
  name: Sauce Labs Jobs Devices Platform API
  slug: open-sauce-labs-platform-api
- collection_type: open
  name: Sauce Labs Jobs Devices Sessions API
  slug: open-sauce-labs-sessions-api
- collection_type: open
  name: Sauce Labs Jobs Devices Users API
  slug: open-sauce-labs-users-api
common:
- group: other
  href: https://artifacts.apis.io/sauce-labs/capabilities/sauce-labs-capability-edges.yml
  title: Sauce Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/sauce-labs-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sauce-labs/overview
- group: agent
  href: https://artifacts.apis.io/sauce-labs/agentic-access/sauce-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sauce-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sauce-labs/security/sauce-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sauce-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sauce-labs/authentication/sauce-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sauce-labs-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://saucelabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.saucelabs.com/dev/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saucelabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sauce-labs
- group: other
  title: ''
  type: X
  url: https://twitter.com/saucelabs
- group: company
  title: ''
  type: Blog
  url: https://saucelabs.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://saucelabs.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.saucelabs.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.saucelabs.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/saucelabs/sauce-api-mcp
- group: build
  title: ''
  type: SDKs
  url: https://github.com/saucelabs/node-saucelabs
- group: design
  href: https://artifacts.apis.io/sauce-labs/vocabulary/sauce-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sauce-labs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sauce-labs/json-ld/sauce-labs-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/sauce-labs-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/sauce-labs/plans/sauce-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sauce-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sauce-labs/rate-limits/sauce-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sauce-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sauce-labs/finops/sauce-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/sauce-labs-finops.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/saucelabs/sauce-docs/blob/1c8b14d77dd01d0a86668448e6c7e67ba111e0d0/.spectral.yaml
created: '2026-06-12'
description: Sauce Labs is a cloud-based cross-browser and mobile app testing platform trusted by over 100,000 customers worldwide. It provides a comprehensive set of REST APIs for managing test jobs, devices, builds, insights, and results across virtual and real device clouds. The platform supports automated testing with frameworks like Appium, Espresso, and XCUITest, and integrates with popular CI/CD pipelines including GitHub Actions. Sauce Labs also offers API testing, contract testing, error reporting, and an MCP server for AI agent integrations.
examples:
- key_count: 3
  name: Sauce Labs Create Session Example
  slug: sauce-labs-create-session-example
- key_count: 2
  name: Sauce Labs Get Platform Status Example
  slug: sauce-labs-get-platform-status-example
finops:
- has_sources: true
  method: generated
  name: Sauce Labs Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: sauce-labs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sauce-labs.png
json_schemas:
- name: Device
  property_count: 4
  slug: sauce-labs-device
- name: Job
  property_count: 34
  slug: sauce-labs-job
- name: Session
  property_count: 7
  slug: sauce-labs-session
jsonld:
- class_count: 2
  name: Sauce Labs Context
  property_count: 48
  slug: sauce-labs-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.saucelabs.com over HTTP.
  name: Sauce Labs MCP Server
  slug: sauce-labs
modified: '2026-06-12'
name: Sauce Labs
nav: Providers
network: true
overview: 'Sauce Labs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Devices API, Job Assets API, Jobs API, and 6 more. Tagged areas include Testing, Cross-Browser Testing, Mobile Testing, Real Devices, and Automation.


  The Sauce Labs catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sauce Labs'' developer surface includes authentication, documentation, engineering blog, pricing, changelog, and 17 more developer resources.'
plans:
- name: Sauce Labs Plans Pricing
  plan_count: 5
  slug: sauce-labs-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Sauce Labs Rate Limits
  slug: sauce-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sauce Labs — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sauce-labs-jsonschema-spectral-rules
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: Sauce Labs — sauce docs rules
  rule_count: 0
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: sauce-labs-sauce-docs-spectral-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.8
  coverage:
    artifact_dirs: 22
    catalog_earned: 63.5
    catalog_earned_first_party: 8.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 37.9
    contract_quality: 60.8
    developer_ergonomics: 31.4
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sauce-labs/sauce-labs-2026-06-20T193442.png
security:
- kind: authentication
  name: Sauce Labs Authentication
  slug: sauce-labs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sauce Labs Domain Security
  slug: sauce-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sauce-labs
tags:
- Testing
- Cross-Browser Testing
- Mobile Testing
- Real Devices
- Automation
- CI/CD
- Quality Assurance
- Developer Tools
website: https://saucelabs.com
---
