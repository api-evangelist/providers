---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Zoomin Agentic Access
  operation_count: 43
  slug: zoomin-agentic-access
  summary_line: 43 operations · 17 acting
api_count: 1
apis:
- baseURL: https://{zoomin-platform-url}
  baseurl_source: declared
  description: The Announcements API from Zoomin — 1 operation(s) for announcements.
  name: Zoomin Announcements API
  slug: zoomin-announcements-api
- baseURL: https://{zoomin-platform-url}
  baseurl_source: declared
  description: The Audit API from Zoomin — 2 operation(s) for audit.
  name: Zoomin Audit API
  slug: zoomin-audit-api
- baseURL: https://{zoomin-platform-url}
  baseurl_source: declared
  description: The Bundle API from Zoomin — 9 operation(s) for bundle.
  name: Zoomin Bundle API
  slug: zoomin-bundle-api
- baseURL: https://{zoomin-platform-url}
  baseurl_source: declared
  description: The Bundle List API from Zoomin — 1 operation(s) for bundle list.
  name: Zoomin Bundle List API
  slug: zoomin-bundle-list-api
- baseURL: https://{zoomin-platform-url}
  baseurl_source: declared
  description: The Categories API from Zoomin — 2 operation(s) for categories.
  name: Zoomin Categories API
  slug: zoomin-categories-api
- baseURL: https://{zoomin-platform-url}
  baseurl_source: declared
  description: The Content Role Group API from Zoomin — 2 operation(s) for content role group.
  name: Zoomin Content Role Group API
  slug: zoomin-content-role-group-api
- baseURL: https://{zoomin-platform-url}
  baseurl_source: declared
  description: The Ratings, comments, votes API from Zoomin — 3 operation(s) for ratings, comments, votes.
  name: Zoomin Ratings, comments, votes API
  slug: zoomin-ratings-comments-votes-api
- baseURL: https://{zoomin-platform-url}
  baseurl_source: declared
  description: The Search API from Zoomin — 1 operation(s) for search.
  name: Zoomin Search API
  slug: zoomin-search-api
- baseURL: https://{zoomin-platform-url}
  baseurl_source: declared
  description: The System API from Zoomin — 1 operation(s) for system.
  name: Zoomin System API
  slug: zoomin-system-api
- baseURL: https://{zoomin-platform-url}
  baseurl_source: declared
  description: The Taxonomy API from Zoomin — 2 operation(s) for taxonomy.
  name: Zoomin Taxonomy API
  slug: zoomin-taxonomy-api
- baseURL: https://{zoomin-platform-url}
  baseurl_source: declared
  description: The Users API from Zoomin — 4 operation(s) for users.
  name: Zoomin Users API
  slug: zoomin-users-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/zoomin/capabilities/zoomin-capability-edges.yml
  title: Zoomin Business Capability Map
  type: CapabilityMap
  url: capabilities/zoomin-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zoomin/agentic-access/zoomin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoomin-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/zoomin/rate-limits/zoomin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoomin-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/zoomin/rules/zoomin-rules.yml
  title: ''
  type: Spectral
  url: rules/zoomin-rules.yml
- group: design
  href: https://artifacts.apis.io/zoomin/json-ld/zoomin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoomin-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoomin/vocabulary/zoomin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoomin-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zoomin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zoomin/data-model/zoomin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoomin-data-model.yml
- group: design
  href: https://artifacts.apis.io/zoomin/conventions/zoomin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoomin-conventions.yml
- group: design
  href: https://artifacts.apis.io/zoomin/errors/zoomin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoomin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoomin/conformance/zoomin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoomin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoomin/well-known/zoomin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoomin-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoomin/hosts/zoomin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoomin-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoomin/integrations/zoomin-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoomin-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoomin/vendors/zoomin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoomin-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zoominsoftware.com/category/onboarding
- group: auth
  href: https://artifacts.apis.io/zoomin/authentication/zoomin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoomin-authentication.yml
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: company
  title: ''
  type: Website
  url: https://www.zoominsoftware.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zoominsoftware.com/
- group: operate
  title: ''
  type: Support
  url: https://zoomin.my.site.com/ServicePortal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoominsoftware.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/legal/privacy/
- group: auth
  href: https://artifacts.apis.io/zoomin/security/zoomin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoomin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zoomin/terms/zoomin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zoomin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zoomin/eligibility/zoomin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zoomin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zoomin/ai-preferences/zoomin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zoomin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zoomin/data-license/zoomin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zoomin-data-license.yml
created: '2026-07-17'
description: Zoomin is a content and knowledge orchestration platform that unifies unstructured product content — documentation, in-product help, knowledge base and community answers — into personalized self-service and in-app experiences across customer support, success and experience teams. Founded in Tel Aviv, Zoomin was acquired by Salesforce on November 1, 2024 and now powers the Unified Knowledge and Agentforce/Data Cloud offerings. Its products include the Content Delivery Platform, Documentation Portal, In-Product Help, Zoomin for ServiceNow, Unified Knowledge and Zoomin Analytics. Zoomin publishes the Zoomin API (OpenAPI 3.0.1, 43 operations), which customers call on their own Zoomin Platform URL with JWT authentication. This profile was surfaced as a Bessemer Venture Partners portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoomin.png
json_schemas:
- name: Announcement
  property_count: 12
  slug: zoomin-announcement
- name: api_bundlelist_body
  property_count: 15
  slug: zoomin-api-bundlelist-body
- name: Bundle
  property_count: 18
  slug: zoomin-bundle
- name: Resource Topic
  property_count: 18
  slug: zoomin-resource-topic
- name: Topic
  property_count: 31
  slug: zoomin-topic
- name: User
  property_count: 13
  slug: zoomin-user
jsonld:
- class_count: 58
  name: Zoomin Context
  property_count: 195
  slug: zoomin-context
layout: provider
modified: '2026-08-21'
name: Zoomin
nav: Providers
network: true
overview: 'Zoomin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Announcements API, Audit API, Bundle API, and 8 more. Tagged areas include Company, Cloud, Content, Documentation, and Knowledge Management.


  The Zoomin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zoomin''s developer surface includes getting-started guide, authentication, documentation, support, and 24 more developer resources.'
plans:
- name: Zoomin Plans Pricing
  plan_count: 0
  slug: zoomin-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: Zoomin Rate Limits
  slug: zoomin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Zoomin API Rules
  rule_count: 48
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 10
  slug: zoomin-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.99
  coverage:
    artifact_dirs: 30
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 66.2
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zoomin/zoomin-2026-09-02T171838.png
security:
- kind: authentication
  name: Zoomin Authentication
  slug: zoomin-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Zoomin Domain Security
  slug: zoomin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: zoomin-retrieve-topic
  slug: zoomin-retrieve-topic
  url: https://artifacts.apis.io/zoomin/skills/zoomin-retrieve-topic.md
- name: zoomin-search-content
  slug: zoomin-search-content
  url: https://artifacts.apis.io/zoomin/skills/zoomin-search-content.md
slug: zoomin
tags:
- Company
- Cloud
- Content
- Documentation
- Knowledge Management
- Customer Service
- Customer Experience
- Analytics
- Salesforce
website: https://www.zoominsoftware.com/
---
