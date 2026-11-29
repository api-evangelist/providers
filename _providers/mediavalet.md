---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 157
  human_in_the_loop: 1
  name: MediaValet Agentic Access
  operation_count: 312
  slug: mediavalet-agentic-access
  summary_line: 312 operations · 157 acting · 1 human-in-the-loop
api_count: 11
apis:
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Core digital asset objects, their media files, renditions, versions, comments, history, faces and video clips. The centre of the MediaValet data model. 54 operations.
  name: MediaValet Assets API
  slug: mediavalet-assets-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Hierarchical categories (folders) that organize assets and carry the permission sets granted to user groups. 18 operations.
  name: MediaValet Categories API
  slug: mediavalet-categories-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Users, their profiles, permissions, entitlements and public self-registration. 18 operations.
  name: MediaValet Users API
  slug: mediavalet-users-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Lightboxes — user-curated collections of assets that can be shared by share code. 15 operations.
  name: MediaValet Lightbox API
  slug: mediavalet-lightbox-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Third-party integration registration — apps, allowed origins for iframe embedding, subscriptions, users and entitlements. 12 operations.
  name: MediaValet Integrations API
  slug: mediavalet-integrations-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Chunked ingest of new files and new asset versions into a library, via MediaValet-issued Azure blob upload URLs. 11 operations.
  name: MediaValet Uploads API
  slug: mediavalet-uploads-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Custom metadata attribute definitions, their data types (including the Status type added in API version 1.1) and embedded-data mappings. 10 operations.
  name: MediaValet Attributes API
  slug: mediavalet-attributes-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Usage and activity reporting across the library. 10 operations.
  name: MediaValet Reports API
  slug: mediavalet-reports-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Asset download requests, packaged downloads and download presets. 9 operations.
  name: MediaValet Downloads API
  slug: mediavalet-downloads-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: In-product notifications and notification preferences. 9 operations.
  name: MediaValet Notification API
  slug: mediavalet-notification-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Sharing of assets and lightboxes with external recipients by share code. 9 operations.
  name: MediaValet Sharing API
  slug: mediavalet-sharing-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Server-side cropping of image assets, including reusable crop templates. 8 operations.
  name: MediaValet Crop API
  slug: mediavalet-crop-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Person and face recognition records used to tag the people appearing in assets. 8 operations.
  name: MediaValet Persons API
  slug: mediavalet-persons-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: SkyHOOK webhook and Azure Event Grid subscription management for MediaValet events. 5 operations.
  name: MediaValet Webhooks API
  slug: mediavalet-webhooks-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Authorization and permission checks for the calling user. 3 operations.
  name: MediaValet Authorization API
  slug: mediavalet-authorization-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: The controlled keyword vocabulary and per-asset tagging, with keyword approval workflow. 3 operations.
  name: MediaValet Keywords API
  slug: mediavalet-keywords-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Search across the library, including the filter and facet grammar. 3 operations.
  name: MediaValet Searches API
  slug: mediavalet-searches-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Library and account configuration. 2 operations.
  name: MediaValet Config API
  slug: mediavalet-config-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: The hypermedia entry point and the bulk batching endpoint. 2 operations.
  name: MediaValet Home API
  slug: mediavalet-home-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Branded Portals — externally shareable, branded views onto a subset of the library.
  name: MediaValet Branded Portals API
  slug: mediavalet-brandedportals-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Introductory and help resources served by the API.
  name: MediaValet Introduction And Help API
  slug: mediavalet-introductionandhelp-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Groupings of controlled-vocabulary keywords.
  name: MediaValet Keyword Groups API
  slug: mediavalet-keywordgroups-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Version 2 of the usage and activity reporting surface.
  name: MediaValet Reports V2 API
  slug: mediavalet-reportsv2-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Groupings of custom metadata attributes.
  name: MediaValet Attribute Groups API
  slug: mediavalet-attribute-groups-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Direct/CDN links to assets and renditions for external distribution.
  name: MediaValet Direct Links API
  slug: mediavalet-direct-links-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Organizational units (libraries) and their configuration.
  name: MediaValet Org unit API
  slug: mediavalet-org-unit-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Saved searches and their execution.
  name: MediaValet Saved Searches API
  slug: mediavalet-saved-searches-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Terms and conditions acceptance.
  name: MediaValet Terms And Conditions API
  slug: mediavalet-terms-and-conditions-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: User groups and group membership.
  name: MediaValet User Groups API
  slug: mediavalet-user-groups-api
artifact_total: 73
asyncapis:
- description: SkyHOOK is MediaValet's event subscription service. It delivers MediaValet asset, category, keyword and attribute events either directly to a subscriber-owned HTTPS endpoint (webhook) or into a privat
  name: MediaValet SkyHOOK Events
  slug: mediavalet-skyhook-asyncapi
collections:
- collection_type: open
  name: MediaValet Assets API
  slug: open-mediavalet-assets-api
- collection_type: open
  name: MediaValet AttributeGroups API
  slug: open-mediavalet-attribute-groups-api
- collection_type: open
  name: MediaValet Attributes API
  slug: open-mediavalet-attributes-api
- collection_type: open
  name: MediaValet Authorization API
  slug: open-mediavalet-authorization-api
- collection_type: open
  name: MediaValet BrandedPortals API
  slug: open-mediavalet-branded-portals-api
- collection_type: open
  name: MediaValet Categories API
  slug: open-mediavalet-categories-api
- collection_type: open
  name: MediaValet Config API
  slug: open-mediavalet-config-api
- collection_type: open
  name: MediaValet Crop API
  slug: open-mediavalet-crop-api
- collection_type: open
  name: MediaValet DirectLinks API
  slug: open-mediavalet-direct-links-api
- collection_type: open
  name: MediaValet Downloads API
  slug: open-mediavalet-downloads-api
- collection_type: open
  name: MediaValet Home API
  slug: open-mediavalet-home-api
- collection_type: open
  name: MediaValet Integrations API
  slug: open-mediavalet-integrations-api
- collection_type: open
  name: MediaValet IntroductionAndHelp API
  slug: open-mediavalet-introduction-and-help-api
- collection_type: open
  name: MediaValet KeywordGroups API
  slug: open-mediavalet-keyword-groups-api
- collection_type: open
  name: MediaValet Keywords API
  slug: open-mediavalet-keywords-api
- collection_type: open
  name: MediaValet Lightbox API
  slug: open-mediavalet-lightbox-api
- collection_type: open
  name: MediaValet Notification API
  slug: open-mediavalet-notification-api
- collection_type: open
  name: MediaValet OrgUnit API
  slug: open-mediavalet-org-unit-api
- collection_type: open
  name: MediaValet Persons API
  slug: open-mediavalet-persons-api
- collection_type: open
  name: MediaValet Reports API
  slug: open-mediavalet-reports-api
- collection_type: open
  name: MediaValet ReportsV2 API
  slug: open-mediavalet-reports-v2-api
- collection_type: open
  name: MediaValet SavedSearches API
  slug: open-mediavalet-saved-searches-api
- collection_type: open
  name: MediaValet Searches API
  slug: open-mediavalet-searches-api
- collection_type: open
  name: MediaValet Sharing API
  slug: open-mediavalet-sharing-api
- collection_type: open
  name: MediaValet TermsAndConditions API
  slug: open-mediavalet-terms-and-conditions-api
- collection_type: open
  name: MediaValet Uploads API
  slug: open-mediavalet-uploads-api
- collection_type: open
  name: MediaValet UserGroups API
  slug: open-mediavalet-user-groups-api
- collection_type: open
  name: MediaValet Users API
  slug: open-mediavalet-users-api
- collection_type: open
  name: MediaValet Webhooks API
  slug: open-mediavalet-webhooks-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mediavalet.com/feed
- group: other
  href: https://artifacts.apis.io/mediavalet/capabilities/mediavalet-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/mediavalet-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mediavalet/agentic-access/mediavalet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mediavalet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mediavalet/authentication/mediavalet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mediavalet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mediavalet/scopes/mediavalet-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mediavalet-scopes.yml
- group: design
  href: https://artifacts.apis.io/mediavalet/conventions/mediavalet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mediavalet-conventions.yml
- group: design
  href: https://artifacts.apis.io/mediavalet/errors/mediavalet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mediavalet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mediavalet/lifecycle/mediavalet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mediavalet-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mediavalet/lifecycle/mediavalet-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mediavalet-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mediavalet/changelog/mediavalet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mediavalet-changelog.yml
- group: design
  href: https://artifacts.apis.io/mediavalet/data-model/mediavalet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mediavalet-data-model.yml
- group: design
  href: https://artifacts.apis.io/mediavalet/conformance/mediavalet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mediavalet-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mediavalet/conformance/mediavalet-conformance.yml
  title: ''
  type: Compliance
  url: conformance/mediavalet-conformance.yml
- group: start
  href: https://artifacts.apis.io/mediavalet/sandbox/mediavalet-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mediavalet-sandbox.yml
- group: design
  href: https://artifacts.apis.io/mediavalet/components/mediavalet-components.yml
  title: ''
  type: Components
  url: components/mediavalet-components.yml
- group: build
  href: https://artifacts.apis.io/mediavalet/packages/mediavalet-packages.yml
  title: ''
  type: Packages
  url: packages/mediavalet-packages.yml
- group: agent
  href: https://artifacts.apis.io/mediavalet/mcp/mediavalet-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mediavalet-mcp.yml
- group: docs
  href: https://artifacts.apis.io/mediavalet/asyncapi/mediavalet-skyhook-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/mediavalet-skyhook-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/mediavalet/asyncapi/mediavalet-skyhook-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/mediavalet-skyhook-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/mediavalet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/mediavalet/overlays/mediavalet-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mediavalet-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mediavalet/llms/mediavalet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mediavalet-llms.txt
- group: agent
  href: https://artifacts.apis.io/mediavalet/well-known/mediavalet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mediavalet-well-known.yml
- group: other
  href: https://artifacts.apis.io/mediavalet/well-known/mediavalet-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/mediavalet-openid-configuration.json
- group: build
  href: https://artifacts.apis.io/mediavalet/collections/mediavalet-api.postman_collection.json
  title: ''
  type: Postman
  url: collections/mediavalet-api.postman_collection.json
- group: build
  href: https://artifacts.apis.io/mediavalet/collections/mediavalet-api.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/mediavalet-api.postman_collection.json
- group: auth
  href: https://artifacts.apis.io/mediavalet/security/mediavalet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mediavalet-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mediavalet/security/mediavalet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mediavalet-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mediavalet/plans/mediavalet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mediavalet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mediavalet/rate-limits/mediavalet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mediavalet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mediavalet/finops/mediavalet-finops.yml
  title: ''
  type: FinOps
  url: finops/mediavalet-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.mediavalet.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.mediavalet.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mediavalet.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mediavalet.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.mediavalet.com/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://developer.mediavalet.com/signup
- group: start
  title: ''
  type: Login
  url: https://developer.mediavalet.com/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mediavalet.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.mediavalet.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mediavalet.com/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mediavalet.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MediaValet
- group: company
  title: ''
  type: Blog
  url: https://www.mediavalet.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mediavalet
- group: commercial
  href: https://artifacts.apis.io/mediavalet/terms/mediavalet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mediavalet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mediavalet/privacy/mediavalet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mediavalet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mediavalet/compliance/mediavalet-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mediavalet-compliance.yml
- group: other
  href: https://artifacts.apis.io/mediavalet/eligibility/mediavalet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mediavalet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mediavalet/ai-preferences/mediavalet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mediavalet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mediavalet/data-license/mediavalet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mediavalet-data-license.yml
created: '2026-07-05'
description: MediaValet is a cloud-native, Microsoft Azure-based digital asset management (DAM) platform for storing, organizing, governing, sharing and distributing an organization's images, videos, documents and other brand, campaign and product assets. Its Open API is a RESTful, JSON, hypermedia-driven service at https://api.mediavalet.com, fronted by Azure API Management and secured with BOTH an OAuth 2.0 / OpenID Connect bearer token (issuer https://iam.mediavalet.com) and a per-account Ocp-Apim-Subscription-Key. The published surface runs to 312 operations across 29 resources - assets, categories, attributes, keywords, uploads, users, user groups, branded portals, lightboxes, direct/CDN links, downloads, sharing, crops, persons, saved searches, reports, notifications, organizational units and third-party integrations - plus SkyHOOK, an event service that delivers CloudEvents 1.0 messages to a webhook or a private Azure Event Grid instance. API versions are selected per request with
  the x-mv-api-version header (1.0 default, 1.1, 1.2). MediaValet publishes no OpenAPI; its machine-readable contract is a Postman Collection v2.1.0 at docs.mediavalet.com, from which the definitions in this repo are derived. Access requires an existing MediaValet subscription and an approved Developer Portal account.
finops:
- has_sources: true
  method: derived
  name: MediaValet Finops
  primary_unit: ''
  service_category: ''
  slug: mediavalet-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mediavalet.png
layout: provider
modified: '2026-10-06'
name: MediaValet
nav: Providers
network: true
overview: 'MediaValet publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Assets API, Categories API, Users API, and 26 more. Tagged areas include Digital Asset Management, Media, Assets, Content, and Marketing.


  The MediaValet catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MediaValet''s developer surface includes authentication, changelog, sandbox, documentation, API reference, getting-started guide, signup flow, and 44 more developer resources.'
plans:
- name: MediaValet Plans Pricing
  plan_count: 0
  slug: mediavalet-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: MediaValet Rate Limits
  slug: mediavalet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: MediaValet API Rules
  rule_count: 67
  severity_counts:
    error: 56
    hint: 0
    info: 4
    warn: 7
  slug: mediavalet-rules
scopes:
- name: MediaValet Scopes
  scope_count: 7
  slug: mediavalet-scopes
  summary_line: 7 scopes · authorizationCode/clientCredentials/password
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.15
  coverage:
    artifact_dirs: 43
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 58.9
    developer_ergonomics: 58.9
    discoverability: 78.6
    operational_transparency: 33.3
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mediavalet/mediavalet-2026-08-07T172338.png
security:
- kind: authentication
  name: MediaValet Authentication
  slug: mediavalet-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: MediaValet Domain Security
  slug: mediavalet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: MediaValet Trust Center
  slug: mediavalet-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 5
skills:
- name: mediavalet-distribute-with-direct-links
  slug: mediavalet-distribute-with-direct-links
- name: mediavalet-search-assets
  slug: mediavalet-search-assets
- name: mediavalet-subscribe-to-events
  slug: mediavalet-subscribe-to-events
- name: mediavalet-tag-and-describe-asset
  slug: mediavalet-tag-and-describe-asset
- name: mediavalet-upload-asset
  slug: mediavalet-upload-asset
slug: mediavalet
tags:
- Digital Asset Management
- Media
- Assets
- Content
- Marketing
- Brand Management
- Cloud Storage
- Metadata
- Video
- Image
- Webhook
- Microsoft Azure
website: https://www.mediavalet.com
---
