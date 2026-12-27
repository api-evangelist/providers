---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://axios-http.com'', ''status'': 301, ''note'': ''declared website redirects to https://axios.rest/ — a different registrable domain (axios-http.com -> axios.rest), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Axios is a promise-based HTTP client for the browser and Node.js with automatic JSON data transformation and request/response interceptors.
  name: Axios
  slug: axios
artifact_total: 23
common:
- group: commercial
  href: https://artifacts.apis.io/axios/plans/axios-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/axios-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/axios/rate-limits/axios-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/axios-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/axios/finops/axios-finops.yml
  title: ''
  type: FinOps
  url: finops/axios-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/axios/axios/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/axios/axios/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/axios/axios/blob/v1.x/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/axios/axios/blob/v1.x/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/axios/axios/blob/v1.x/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/axios/axios/blob/v1.x/LICENSE
- group: auth
  href: https://artifacts.apis.io/axios/security/axios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axios-http.com
- group: docs
  title: ''
  type: Documentation
  url: https://axios-http.com/docs/intro
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/axios/axios
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/axios/axios
- group: build
  title: npm Package
  type: SDKs
  url: https://www.npmjs.com/package/axios
- group: commercial
  href: https://artifacts.apis.io/axios/data-license/axios-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/axios-data-license.yml
created: '2026-03-27'
description: Axios is a promise-based HTTP client for the browser and Node.js with automatic JSON data transformation and request/response interceptors.
features:
- description: Built on promises for clean async/await and .then() chaining patterns.
  name: Promise-Based
- description: Works in both browser and Node.js environments with automatic XHR/http adapter selection.
  name: Browser and Node.js Support
- description: Automatically serializes JavaScript objects to JSON and parses JSON responses.
  name: Automatic JSON Transformation
- description: Add custom logic to requests and responses before they are handled.
  name: Request and Response Interceptors
- description: Cancel in-flight requests using AbortController or the CancelToken API.
  name: Request Cancellation
- description: Built-in client-side XSRF protection support.
  name: XSRF Protection
- description: Configure request timeouts for automatic cancellation of long-running requests.
  name: Timeout Support
- description: Track upload and download progress with onUploadProgress and onDownloadProgress callbacks.
  name: Progress Tracking
finops:
- has_sources: false
  method: generated
  name: Axios Finops
  primary_unit: request
  service_category: API
  slug: axios-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/axios.png
integrations:
- description: Commonly used for data fetching in React applications with hooks.
  name: React
- description: Official recommendation for HTTP requests in Vue.js applications.
  name: Vue.js
- description: Used for server-side HTTP requests with the native http/https adapter.
  name: Node.js
- description: First-class TypeScript support with bundled type definitions.
  name: TypeScript
- description: Easily mocked with jest.mock() for unit testing HTTP-dependent code.
  name: Jest
layout: provider
modified: '2026-04-19'
name: Axios
nav: Providers
network: true
overview: 'Axios is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Clients, HTTP Client, JavaScript, and Node.js.


  Axios'' developer surface includes documentation and 15 more developer resources.'
plans:
- name: Axios Plans Pricing
  plan_count: 3
  slug: axios-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Axios Rate Limits
  slug: axios-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: base
      contribution: 8.41
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 15.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 39.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 23.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axios/axios-2026-06-20T172811.png
security:
- kind: domain-security
  name: Axios Domain Security
  slug: axios-domain-security
  summary_line: TLSv1.3 · HSTS
slug: axios
tags:
- Clients
- HTTP Client
- JavaScript
- Node.js
use_cases:
- description: Consume RESTful APIs from frontend applications and Node.js servers.
  name: REST API Consumption
- description: Upload files with progress tracking to backend services.
  name: File Uploads
- description: Add auth tokens and headers automatically via request interceptors.
  name: Authentication
- description: Fetch data in React, Vue, Angular, and other JavaScript frameworks.
  name: Data Fetching
- description: Test API integrations in Node.js scripts and test suites.
  name: API Testing
website: https://axios-http.com
---
