---
access_model:
  confidence: high
  label: Contact Sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - https://www.brandwatch.com/plans/
  - https://developers.brandwatch.com/docs/authenticate
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Query Brandwatch''s content library or imported data to return aggregated statistics and computed analysis. Enables programmatic access to brand mention analytics, sentiment scores, volume trends, and '
  name: Brandwatch Analysis API
  slug: analysis-api
- description: Import unstructured data from any source for analysis alongside consumer conversation data. Enables organizations to blend proprietary data with Brandwatch's social intelligence for unified analytics.
  name: Brandwatch Data Upload API
  slug: data-upload-api
- description: Integrate owned social media metrics into external analytics solutions for custom reporting. Enables organizations to combine their social channel performance data with Brandwatch's audience intellige
  name: Brandwatch Measure API
  slug: measure-api
- description: Export social publishing data to integrate with content management systems. Enables workflow automation between Brandwatch's publishing tools and external CMS platforms for unified content operations.
  name: Brandwatch Publish API
  slug: publish-api
- description: Consolidate conversations from social media inboxes with customer inquiries across platforms. Enables integration of Brandwatch's engagement tools with CRM and customer service systems for unified con
  name: Brandwatch Engage API
  slug: engage-api
- baseURL: https://api.brandwatch.com
  baseurl_source: declared
  description: The Client API from Brandwatch — 1 operation(s) for client.
  name: Brandwatch Client API
  phrasing_intents:
  - id: retrieving-the-current-client
    intent: Get information about my client
    question: Which client am I logged in as?
  phrasing_ops: 1
  slug: brandwatch-client-api
- baseURL: https://api.brandwatch.com
  baseurl_source: declared
  description: The Data API from Brandwatch — 2 operation(s) for data.
  name: Brandwatch Data API
  phrasing_intents:
  - id: basic-charts-1
    intent: Chart mentions by two dimensions
    question: Can I chart Brandwatch mentions over time by country and language?
  - id: twitter-insights-1
    intent: Break down Twitter hashtag use
    question: Which hashtags are trending in my Brandwatch data?
  phrasing_ops: 2
  slug: brandwatch-data-api
- baseURL: https://api.brandwatch.com
  baseurl_source: declared
  description: The Me API from Brandwatch — 1 operation(s) for me.
  name: Brandwatch Me API
  phrasing_intents:
  - id: the-me-call-1
    intent: Get my user and client info in one call
    question: How do I see both my user profile and client details in one Brandwatch Me call?
  phrasing_ops: 1
  slug: brandwatch-me-api
- baseURL: https://api.brandwatch.com
  baseurl_source: declared
  description: The Project API from Brandwatch — 1 operation(s) for project.
  name: Brandwatch Project API
  phrasing_intents:
  - id: creating-location-lists-1
    intent: Create a location list
    question: How do I group a set of countries into a location list?
  phrasing_ops: 1
  slug: brandwatch-project-api
- baseURL: https://api.brandwatch.com
  baseurl_source: declared
  description: The Projects API from Brandwatch — 26 operation(s) for projects.
  name: Brandwatch Projects API
  phrasing_intents:
  - id: retrieving-project-summary
    intent: List all projects
    question: Which projects do I have in Brandwatch Consumer Research?
  - id: retrieving-specific-project-summary
    intent: Get a project's information
    question: What are the details of one project?
  - id: retrieving-queries-1
    intent: List query summaries in a project
    question: What queries are in a project, as a quick list?
  - id: retrieving-detailed-summary-all-queries
    intent: Get detailed summaries of all queries
    question: Can I see the full details of every query in a project?
  - id: retrieve-details-specific-query
    intent: Get one query's details
    question: What are the details of a single query?
  - id: deleting-queries-1
    intent: Delete a query
    question: Can I delete a query from a project?
  - id: retrieving-query-groups-1
    intent: List query groups in a project
    question: What query groups have I created?
  - id: deleting-query-groups-1
    intent: Delete a query group
    question: Can I delete a query group?
  phrasing_ops: 29
  slug: brandwatch-projects-api
- baseURL: https://api.brandwatch.com
  baseurl_source: declared
  description: The User API from Brandwatch — 1 operation(s) for user.
  name: Brandwatch User API
  phrasing_intents:
  - id: retrieving-the-current-user
    intent: Get the logged-in user
    question: Who am I logged in as?
  phrasing_ops: 1
  slug: brandwatch-user-api
- baseURL: https://api.brandwatch.com
  baseurl_source: declared
  description: The Oauth API from Brandwatch — 1 operation(s) for oauth.
  name: Brandwatch OAUTH API
  phrasing_intents:
  - id: authentication
    intent: Get an API token for Consumer Research
    question: How do I get an access token to call the Consumer Research API?
  phrasing_ops: 1
  slug: brandwatch-oauth-api
artifact_total: 27
collections:
- collection_type: open
  name: Consumer Research API
  slug: open-brandwatch-consumer-research-authentication
- collection_type: open
  name: Consumer Research API
  slug: open-brandwatch-consumer-research
common:
- group: other
  href: https://artifacts.apis.io/brandwatch/capabilities/brandwatch-capability-edges.yml
  title: Brandwatch Business Capability Map
  type: CapabilityMap
  url: capabilities/brandwatch-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/brandwatch/scopes/brandwatch-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brandwatch-scopes.yml
- group: auth
  href: https://artifacts.apis.io/brandwatch/authentication/brandwatch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brandwatch-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brandwatch/security/brandwatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandwatch-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brandwatchltd
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brandwatch
- group: company
  title: ''
  type: Website
  url: https://www.brandwatch.com
- group: other
  title: ''
  type: APIProducts
  url: https://www.brandwatch.com/products/apis/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.brandwatch.com
- group: build
  title: ''
  type: Integrations
  url: https://www.brandwatch.com/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.brandwatch.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.brandwatch.com/blog/feed/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.brandwatch.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.brandwatch.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.brandwatch.com/customer-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.brandwatch.com/
- group: operate
  title: ''
  type: Community
  url: https://community.brandwatch.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brandwatch.com/plans/
- group: start
  title: ''
  type: Login
  url: https://login.brandwatch.com/
- group: other
  title: ''
  type: OpenIDConnect
  url: https://signin.brandwatch.com/auth/realms/bwone/.well-known/openid-configuration
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cision.com/legal/msa/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brandwatch.com/legal/user-privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.brandwatch.com/
- group: operate
  href: https://artifacts.apis.io/brandwatch/changelog/brandwatch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/brandwatch-changelog.yml
- group: design
  href: https://artifacts.apis.io/brandwatch/lifecycle/brandwatch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brandwatch-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brandwatch/conventions/brandwatch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brandwatch-conventions.yml
- group: design
  href: https://artifacts.apis.io/brandwatch/conformance/brandwatch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brandwatch-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.brandwatch.com/legal/information-security/
- group: auth
  href: https://artifacts.apis.io/brandwatch/security/brandwatch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/brandwatch-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.brandwatch.com/legal/information-security/
- group: auth
  href: https://artifacts.apis.io/brandwatch/security/brandwatch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brandwatch-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/brandwatch/well-known/brandwatch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brandwatch-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://developers.brandwatch.com/.well-known/api-catalog
- group: build
  href: https://artifacts.apis.io/brandwatch/packages/brandwatch-packages.yml
  title: ''
  type: Packages
  url: packages/brandwatch-packages.yml
- group: build
  href: https://artifacts.apis.io/brandwatch/packages/brandwatch-packages.yml
  title: ''
  type: SDKs
  url: packages/brandwatch-packages.yml
- group: operate
  href: https://artifacts.apis.io/brandwatch/rate-limits/brandwatch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brandwatch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brandwatch/plans/brandwatch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brandwatch-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/brandwatch/finops/brandwatch-finops.yml
  title: ''
  type: FinOps
  url: finops/brandwatch-finops.yml
- group: design
  href: https://artifacts.apis.io/brandwatch/errors/brandwatch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brandwatch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brandwatch/data-model/brandwatch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brandwatch-data-model.yml
- group: agent
  href: https://artifacts.apis.io/brandwatch/mcp/brandwatch-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/brandwatch-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brandwatch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/brandwatch/llms/brandwatch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brandwatch-llms.txt
- group: other
  href: https://artifacts.apis.io/brandwatch/overlays/brandwatch-consumer-research-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brandwatch-consumer-research-overlay.yaml
- group: other
  href: https://artifacts.apis.io/brandwatch/privacy/brandwatch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brandwatch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brandwatch/compliance/brandwatch-compliance.yml
  title: ''
  type: Attestations
  url: compliance/brandwatch-compliance.yml
created: '2025-03-01'
description: Brandwatch is a leading consumer intelligence and social media analytics platform providing access to trillions of consumer conversations. The platform offers six distinct APIs for analysis, data upload, consumer research, social metrics, publishing, and engagement. Businesses use Brandwatch to track brand mentions, monitor competitors, analyze sentiment, and integrate social data with existing analytics and CRM systems for strategic decision-making.
finops:
- has_sources: true
  method: derived
  name: Brandwatch Finops
  primary_unit: ''
  service_category: ''
  slug: brandwatch-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brandwatch.png
layout: provider
modified: '2026-08-13'
name: Brandwatch
nav: Providers
network: true
overview: 'Brandwatch publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Client API, Data API, Me API, and 9 more. Tagged areas include Analytics, Social Media, Social Media Monitoring, Consumer Intelligence, and Brand Management.


  The Brandwatch catalog on APIs.io includes 1 Spectral governance ruleset.


  Brandwatch''s developer surface includes authentication, documentation, engineering blog, getting-started guide, support, pricing, changelog, and 39 more developer resources.'
plans:
- name: Brandwatch Plans Pricing
  plan_count: 0
  slug: brandwatch-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Brandwatch Rate Limits
  slug: brandwatch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Brandwatch API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 5
  slug: brandwatch-rules
scopes:
- name: Brandwatch Scopes
  scope_count: 3
  slug: brandwatch-scopes
  summary_line: 3 scopes · password
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.0
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 57.4
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 60.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 42.9
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/brandwatch/brandwatch-2026-06-20T173633.png
security:
- kind: authentication
  name: Brandwatch Authentication
  slug: brandwatch-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Brandwatch Domain Security
  slug: brandwatch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Brandwatch Vulnerability Disclosure
  slug: brandwatch-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Brandwatch Trust Center
  slug: brandwatch-trust-center
  summary_line: ISO/IEC 27001:2022
skill_count: 4
skills:
- name: Authenticate to Brandwatch and discover the account
  slug: brandwatch-authenticate-and-discover
  url: https://artifacts.apis.io/brandwatch/skills/brandwatch-authenticate-and-discover.md
- name: Get aggregated Brandwatch analytics instead of raw mentions
  slug: brandwatch-chart-and-topic-analysis
  url: https://artifacts.apis.io/brandwatch/skills/brandwatch-chart-and-topic-analysis.md
- name: Manage Brandwatch project taxonomy
  slug: brandwatch-manage-taxonomy
  url: https://artifacts.apis.io/brandwatch/skills/brandwatch-manage-taxonomy.md
- name: Retrieve and page Brandwatch mentions
  slug: brandwatch-retrieve-mentions
  url: https://artifacts.apis.io/brandwatch/skills/brandwatch-retrieve-mentions.md
slug: brandwatch
tags:
- Analytics
- Social Media
- Social Media Monitoring
- Consumer Intelligence
- Brand Management
- Sentiment Analysis
website: https://www.brandwatch.com
---
