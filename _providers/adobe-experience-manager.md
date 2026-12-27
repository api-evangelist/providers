---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: negotiable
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 21.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Adobe Experience Manager Agentic Access
  operation_count: 14
  slug: adobe-experience-manager-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- description: Collection of REST and GraphQL APIs for AEM as a Cloud Service covering Content Fragment delivery and management, Sites authoring, Dynamic Media asset delivery, Forms, and infrastructure. Authenticati
  name: Adobe Experience Manager APIs
  slug: apis
- baseURL: https://author-<tenant>.adobeaemcloud.com
  baseurl_source: declared
  description: AEM Launches for Content Fragments (experimental)
  name: Adobe Experience Manager Launches API
  phrasing_intents:
  - id: getRoot
    intent: List content fragment launches
    question: Which content fragment launches exist in my AEM instance?
  - id: postRoot
    intent: Create a content fragment launch
    question: How do I create a new launch for a content fragment?
  - id: getByLaunchId
    intent: Get a content fragment launch
    question: What are the details of one content fragment launch?
  - id: putByLaunchId
    intent: Update a content fragment launch
    question: Can I edit an existing content fragment launch?
  - id: deleteByLaunchId
    intent: Delete a content fragment launch
    question: How do I delete a content fragment launch?
  - id: getByLaunchIdSources
    intent: List sources of a content fragment launch
    question: Which sources feed a content fragment launch?
  - id: postByLaunchIdSources
    intent: Add a source to a content fragment launch
    question: How do I add another source branch to a content fragment launch?
  - id: postByLaunchIdRebase
    intent: Rebase a content fragment launch onto production
    question: How do I rebase a content fragment launch onto current production content?
  phrasing_ops: 14
  slug: adobe-experience-manager-launches-api
artifact_total: 11
collections:
- collection_type: open
  name: Adobe Experience Manager APIs Launches API
  slug: open-adobe-experience-manager-launches-api
- collection_type: open
  name: Adobe Experience Manager APIs
  slug: open-adobe-experience-manager
common:
- group: agent
  href: https://artifacts.apis.io/adobe-experience-manager/agentic-access/adobe-experience-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adobe-experience-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/adobe-experience-manager/security/adobe-experience-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adobe-experience-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adobe-experience-manager/security/adobe-experience-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adobe-experience-manager-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/adobe-experience-manager/authentication/adobe-experience-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adobe-experience-manager-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adobe-experience-manager/scopes/adobe-experience-manager-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adobe-experience-manager-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aemsites
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/adobe-experience-manager
- group: company
  title: ''
  type: Website
  url: https://business.adobe.com/products/experience-manager/adobe-experience-manager.html
- group: docs
  title: ''
  type: Documentation
  url: https://experienceleague.adobe.com/docs/experience-manager-cloud-service.html
- group: commercial
  title: ''
  type: Pricing
  url: https://business.adobe.com/products/experience-manager/adobe-experience-manager.html
- group: start
  title: ''
  type: Signup
  url: https://business.adobe.com/request-consultation/experience-cloud.html
created: '2026-05-11'
description: Adobe Experience Manager (AEM) is an enterprise content management solution for building websites, mobile apps, and forms, combining a digital asset management system, content fragment authoring, and adaptive forms in a single platform delivered as a cloud service. AEM provides REST APIs, GraphQL endpoints, and Java/JavaScript SDKs for content delivery, authoring, asset management, and infrastructure operations. Authentication for AEM as a Cloud Service uses Adobe IMS OAuth 2.0 service tokens.
graphqls:
- description: Collection of REST and GraphQL APIs for AEM as a Cloud Service covering Content Fragment delivery and management, Sites authoring, Dynamic Media asset delivery, Forms, and infrastructure. Authenticati
  name: Adobe Experience Manager GraphQL API
  slug: adobe-experience-manager-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adobe-experience-manager.png
layout: provider
modified: '2026-05-11'
name: Adobe Experience Manager
nav: Providers
network: true
overview: 'Adobe Experience Manager publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Launches API, and 1 more. Tagged areas include Content Management, Enterprise CMS, Digital Asset Management, Headless CMS, and Content Fragments.


  The Adobe Experience Manager catalog on APIs.io includes 1 Spectral governance ruleset.


  Adobe Experience Manager''s developer surface includes authentication, documentation, pricing, signup flow, and 7 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Adobe Experience Manager API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: adobe-experience-manager-rules
scopes:
- name: Adobe Experience Manager Scopes
  scope_count: 6
  slug: adobe-experience-manager-scopes
  summary_line: 6 scopes · clientCredentials
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.33
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 43.3
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adobe-experience-manager/adobe-experience-manager-2026-06-20T164924.png
security:
- kind: authentication
  name: Adobe Experience Manager Authentication
  slug: adobe-experience-manager-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Adobe Experience Manager Domain Security
  slug: adobe-experience-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Adobe Experience Manager Vulnerability Disclosure
  slug: adobe-experience-manager-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: adobe-experience-manager
tags:
- Content Management
- Enterprise CMS
- Digital Asset Management
- Headless CMS
- Content Fragments
- Adaptive Forms
website: https://business.adobe.com/products/experience-manager/adobe-experience-manager.html
---
