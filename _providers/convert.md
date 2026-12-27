---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 145
  human_in_the_loop: 5
  name: Convert Agentic Access
  operation_count: 208
  slug: convert-agentic-access
  summary_line: 208 operations · 145 acting · 5 human-in-the-loop
api_count: 1
apis:
- description: Convert Experiences REST API v2 manages accounts, projects, experiments, goals, audiences, locations, reports, and collaborators. Requests are signed via HMAC.
  name: Convert Experiences REST API v2
  slug: convert-rest-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Account is the entity that contains all data. An account is owned by an user and in which more other users can have different permissions, account wide or at project level
  name: Convert Accounts API
  slug: convert-accounts-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: The AI content API from Convert — 2 operation(s) for ai content.
  name: Convert AI content API
  slug: convert-ai-content-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: API Keys are used to authenticate requests from Server side applications that access this API
  name: Convert API Keys API
  slug: convert-api-keys-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Audiences let you segment your users in the ways that are important to your business. You can segment by event (e.g., session_start or level_up) and by user property (e.g., Browser/OS, Geo, Language),
  name: Convert Audiences API
  slug: convert-audiences-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: The Bulk API from Convert — 19 operation(s) for bulk.
  name: Convert Bulk API
  slug: convert-bulk-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Various endpoints that allow Image Assets loaded through Convert's CDN to be managed
  name: Convert Cdn Images API
  slug: convert-cdn-images-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Convert Experiences organizes customer data into Accounts(which are billable entities) and gives Users access to accounts under different roles. By default the **user that initially setups an account*
  name: Convert Collaborators API
  slug: convert-collaborators-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: 'In order to use the Convert app, user has two options to authenticate requests: * Provide authorization token with each request works best for backend systems * Authenticate once using username/passwo'
  name: Convert Cookie Authentication API
  slug: convert-cookie-authentication-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Domains define websites which will be used in experiences in your projects.
  name: Convert Domains API
  slug: convert-domains-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Convert Experience's Sections provides API to update Sections of an experience.
  name: Convert Experience Sections API
  slug: convert-experience-sections-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Each **Experience** has one or more **Variations** which are presented to different groups of visitor in order to monitor the results of different changes or to personalize visitor's experience
  name: Convert Experience Variations API
  slug: convert-experience-variations-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Convert Experiences provides a couple different experiences types. A/B, Split URL, Multivariate (MVT), Deploys, A/A and Multi-page (funnel) testing. To learn more, see <a href="https://support.convert
  name: Convert Experiences API
  slug: convert-experiences-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Endpoints to retrieve heatmap background and overlay images (Convert Signals™). Filters such as device and interaction type are passed in the request body.
  name: Convert Experiences Heatmaps API
  slug: convert-experiences-heatmaps-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Specification for different reports data that can be retrieved for experiences
  name: Convert Experiences Reports API
  slug: convert-experiences-reports-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Features can be created only under **Fullstack** Projects
  name: Convert Features API
  slug: convert-features-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Various endpoints that allow File Assets loaded through Convert's to be managed
  name: Convert Files API
  slug: convert-files-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Goals measure how well your site fulfills your target objectives. A goal represents a completed activity, called a conversion, that contributes to the success of your business. Examples of goals inclu
  name: Convert Goals API
  slug: convert-goals-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: A hypothesis is an assumption that a proposed change in your website would lead to visitors taking the action that you want them to. Read more information about <a href="https://support.convert.com/hc
  name: Convert Hypotheses API
  slug: convert-hypotheses-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: The Knowledge Bases API from Convert — 7 operation(s) for knowledge bases.
  name: Convert Knowledge Bases API
  slug: convert-knowledge-bases-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Locations let you target your experiences in the ways that are important to your business.
  name: Convert Locations API
  slug: convert-locations-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: 'Delegated authorization endpoints for third-party OAuth clients. Typical flow: * OAuth client initiates GET request in browser (`/oauth/authorize`) with `client_id` + `response_type=code` + `scope` + '
  name: Convert OAuth Authorization API
  slug: convert-oauth-authorization-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: The Observations API from Convert — 7 operation(s) for observations.
  name: Convert Observations API
  slug: convert-observations-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: 'Once you start using Convert Experiences, you will have a growing number of experiences to manage. Projects help you keep everything organized across multiple sites. Each project has its own tracking '
  name: Convert Projects API
  slug: convert-projects-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: The SDK Keys API from Convert — 4 operation(s) for sdk keys.
  name: Convert SDK Keys API
  slug: convert-sdk-keys-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Convert Experience's Versions provides API to update Versions inside an experience's Section
  name: Convert Section Versions API
  slug: convert-section-versions-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Tags define tag labels for your project.
  name: Convert Tags API
  slug: convert-tags-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Authenticated user related endpoints
  name: Convert User API
  slug: convert-user-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Each **Experience's Variation** has one or more **Changes**; a change represent the actual modification that is applied to a visitor. It can be a piece of javascript or CSS code for web experiences or
  name: Convert Version Changes API
  slug: convert-version-changes-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Endpoints for managing visitor data placeholders personalization data. Visitor data placeholders define dynamic content that can be personalized for individual visitors or groups.
  name: Convert Visitor Data Placeholders API
  slug: convert-visitor-data-placeholders-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Visitor Insights for the project
  name: Convert Visitor Insights API
  slug: convert-visitor-insights-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: The Visitors Data API from Convert — 7 operation(s) for visitors data.
  name: Convert Visitors Data API
  slug: convert-visitors-data-api
- baseURL: https://api.convert.com/api/v2
  baseurl_source: declared
  description: Manage OAuth clients and authorized sessions.
  name: Convert O Auth API
  slug: convert-oauth-api
artifact_total: 74
collections:
- collection_type: open
  name: Convert Accounts API
  slug: open-convert-accounts-api
- collection_type: open
  name: Convert Accounts AI content API
  slug: open-convert-ai-content-api
- collection_type: open
  name: Convert Accounts API Keys API
  slug: open-convert-api-keys-api
- collection_type: open
  name: Convert Accounts Audiences API
  slug: open-convert-audiences-api
- collection_type: open
  name: Convert Accounts Bulk API
  slug: open-convert-bulk-api
- collection_type: open
  name: Convert Accounts Cdn Images API
  slug: open-convert-cdn-images-api
- collection_type: open
  name: Convert Accounts Collaborators API
  slug: open-convert-collaborators-api
- collection_type: open
  name: Convert Accounts Cookie Authentication API
  slug: open-convert-cookie-authentication-api
- collection_type: open
  name: Convert Accounts Domains API
  slug: open-convert-domains-api
- collection_type: open
  name: Convert Accounts Experience Sections API
  slug: open-convert-experience-sections-api
- collection_type: open
  name: Convert Accounts Experience Variations API
  slug: open-convert-experience-variations-api
- collection_type: open
  name: Convert Accounts Experiences API
  slug: open-convert-experiences-api
- collection_type: open
  name: Convert Accounts Experiences Heatmaps API
  slug: open-convert-experiences-heatmaps-api
- collection_type: open
  name: Convert Accounts Experiences Reports API
  slug: open-convert-experiences-reports-api
- collection_type: open
  name: Convert Accounts Features API
  slug: open-convert-features-api
- collection_type: open
  name: Convert Accounts Files API
  slug: open-convert-files-api
- collection_type: open
  name: Convert Accounts Goals API
  slug: open-convert-goals-api
- collection_type: open
  name: Convert Accounts Hypotheses API
  slug: open-convert-hypotheses-api
- collection_type: open
  name: Convert Accounts Knowledge Bases API
  slug: open-convert-knowledge-bases-api
- collection_type: open
  name: Convert Accounts Locations API
  slug: open-convert-locations-api
- collection_type: open
  name: Convert Accounts OAuth API
  slug: open-convert-oauth-api
- collection_type: open
  name: Convert Accounts OAuth Authorization API
  slug: open-convert-oauth-authorization-api
- collection_type: open
  name: Convert Accounts Observations API
  slug: open-convert-observations-api
- collection_type: open
  name: Convert Accounts Projects API
  slug: open-convert-projects-api
- collection_type: open
  name: Convert Accounts SDK Keys API
  slug: open-convert-sdk-keys-api
- collection_type: open
  name: Convert Accounts Section Versions API
  slug: open-convert-section-versions-api
- collection_type: open
  name: Convert Accounts Tags API
  slug: open-convert-tags-api
- collection_type: open
  name: Convert Accounts User API
  slug: open-convert-user-api
- collection_type: open
  name: Convert Accounts Version Changes API
  slug: open-convert-version-changes-api
- collection_type: open
  name: Convert Accounts Visitor Data Placeholders API
  slug: open-convert-visitor-data-placeholders-api
- collection_type: open
  name: Convert Accounts Visitor Insights API
  slug: open-convert-visitor-insights-api
- collection_type: open
  name: Convert Accounts Visitors Data API
  slug: open-convert-visitors-data-api
- collection_type: open
  name: Convert API
  slug: open-convert
common:
- group: other
  href: https://artifacts.apis.io/convert/capabilities/convert-capability-edges.yml
  title: Convert Business Capability Map
  type: CapabilityMap
  url: capabilities/convert-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/convert/agentic-access/convert-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/convert-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/convert/security/convert-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/convert-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/convert/security/convert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convert-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/convert/authentication/convert-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convert-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.convert.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.convert.com/doc/v2/
- group: commercial
  href: https://artifacts.apis.io/convert/plans/convert-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/convert-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/convert/rate-limits/convert-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/convert-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/convert/finops/convert-finops.yml
  title: ''
  type: FinOps
  url: finops/convert-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.convert.com/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://www.convert.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.convert.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/convert/compliance/convert-compliance.yml
  title: ''
  type: Attestations
  url: compliance/convert-compliance.yml
created: '2026-05-08'
description: Convert is an A/B testing and experimentation platform with privacy-first analytics and integrations for marketers and developers.
finops:
- has_sources: true
  method: generated
  name: Convert Finops
  primary_unit: ''
  service_category: A/B Testing
  slug: convert-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/convert.png
layout: provider
modified: '2026-05-08'
name: Convert
nav: Providers
network: true
overview: 'Convert publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Accounts API, AI content API, API Keys API, and 30 more. Tagged areas include Experimentation, A/B Testing, Conversion Optimization, Personalization, and Analytics.


  The Convert catalog on APIs.io includes 1 Spectral governance ruleset.


  Convert''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Convert Plans Pricing
  plan_count: 1
  slug: convert-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Convert Rate Limits
  slug: convert-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Convert API Rules
  rule_count: 48
  severity_counts:
    error: 30
    hint: 0
    info: 2
    warn: 16
  slug: convert-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.75
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 52.8
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 32
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/convert/convert-2026-06-20T174956.png
security:
- kind: authentication
  name: Convert Authentication
  slug: convert-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Convert Domain Security
  slug: convert-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Convert Trust Center
  slug: convert-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: convert
tags:
- Experimentation
- A/B Testing
- Conversion Optimization
- Personalization
- Analytics
website: https://www.convert.com/
---
