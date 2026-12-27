---
access_model:
  confidence: high
  label: Enterprise contract; API credentials provisioned per health system
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans/dexcare-plans-pricing.yml
  - https://developers.dexcarehealth.com/api/
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: RESTful service for accessing business information and performing actions against DexCare-managed healthcare environments. The umbrella reference covering the Patient and Reporting surfaces, which are
  name: DexCare REST API
  slug: dexcare-rest-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  conformant_ops: 0
  description: The assignmentqualifiers API from DexCare — 1 operation(s) for assignmentqualifiers.
  name: DexCare Assignmentqualifiers API
  slug: dexcare-assignmentqualifiers-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The external API from DexCare — 2 operation(s) for external.
  name: DexCare External API
  slug: dexcare-external-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  conformant_ops: 0
  description: The modalities API from DexCare — 1 operation(s) for modalities.
  name: DexCare Modalities API
  slug: dexcare-modalities-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The OmniAnalytics API from DexCare — 1 operation(s) for omnianalytics.
  name: DexCare Omni Analytics API
  slug: dexcare-omnianalytics-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The OmniData API from DexCare — 1 operation(s) for omnidata.
  name: DexCare Omni Data API
  slug: dexcare-omnidata-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The OmniSearch API from DexCare — 1 operation(s) for omnisearch.
  name: DexCare Omni Search API
  slug: dexcare-omnisearch-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The OmniSearchAnalytics API from DexCare — 1 operation(s) for omnisearchanalytics.
  name: DexCare Omni Search Analytics API
  slug: dexcare-omnisearchanalytics-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The OmniSearchFacets API from DexCare — 1 operation(s) for omnisearchfacets.
  name: DexCare Omni Search Facets API
  slug: dexcare-omnisearchfacets-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The OmniSitemap API from DexCare — 1 operation(s) for omnisitemap.
  name: DexCare Omni Sitemap API
  slug: dexcare-omnisitemap-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The OmniSlugs API from DexCare — 1 operation(s) for omnislugs.
  name: DexCare Omni Slugs API
  slug: dexcare-omnislugs-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The OmniSynonyms API from DexCare — 1 operation(s) for omnisynonyms.
  name: DexCare Omni Synonyms API
  slug: dexcare-omnisynonyms-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The Pdm API from DexCare — 2 operation(s) for pdm.
  name: DexCare Pdm API
  slug: dexcare-pdm-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The Providers API from DexCare — 1 operation(s) for providers.
  name: DexCare Providers API
  slug: dexcare-providers-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The queued-guest-visit API from DexCare — 1 operation(s) for queued-guest-visit.
  name: DexCare Queued Guest Visit API
  slug: dexcare-queued-guest-visit-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The Slots API from DexCare — 3 operation(s) for slots.
  name: DexCare Slots API
  slug: dexcare-slots-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The tokbox API from DexCare — 1 operation(s) for tokbox.
  name: DexCare Tokbox API
  slug: dexcare-tokbox-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The virtual-visits API from DexCare — 1 operation(s) for virtual-visits.
  name: DexCare Virtual Visits API
  slug: dexcare-virtual-visits-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  description: The visits API from DexCare — 3 operation(s) for visits.
  name: DexCare Visits API
  slug: dexcare-visits-api
- baseURL: https://api.care.dexcarehealth.com
  baseurl_source: declared
  conformant_ops: 0
  description: The waittimes API from DexCare — 2 operation(s) for waittimes.
  name: DexCare Waittimes API
  slug: dexcare-waittimes-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/dexcare/capabilities/dexcare-capability-edges.yml
  title: DexCare Business Capability Map
  type: CapabilityMap
  url: capabilities/dexcare-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/dexcare/overlays/dexcare-visit-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dexcare-visit-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dexcare/overlays/dexcare-care-options-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dexcare-care-options-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dexcare/overlays/dexcare-slots-availability-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dexcare-slots-availability-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dexcare/overlays/dexcare-visit-booking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dexcare-visit-booking-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dexcare/overlays/dexcare-omni-search-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dexcare-omni-search-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dexcare/overlays/dexcare-provider-data-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dexcare-provider-data-management-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://dexcare.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.dexcarehealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.dexcarehealth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.dexcarehealth.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.dexcarehealth.com/jssdk/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DexCare
- group: company
  title: ''
  type: Blog
  url: https://dexcare.com/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dexcare.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dexcare.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://developers.dexcarehealth.com/home/support
- group: build
  href: https://artifacts.apis.io/dexcare/packages/dexcare-packages.yml
  title: ''
  type: Packages
  url: packages/dexcare-packages.yml
- group: build
  href: https://artifacts.apis.io/dexcare/packages/dexcare-packages.yml
  title: ''
  type: SDKs
  url: packages/dexcare-packages.yml
- group: auth
  href: https://artifacts.apis.io/dexcare/authentication/dexcare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dexcare-authentication.yml
- group: design
  href: https://artifacts.apis.io/dexcare/conventions/dexcare-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dexcare-conventions.yml
- group: design
  href: https://artifacts.apis.io/dexcare/errors/dexcare-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dexcare-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dexcare/lifecycle/dexcare-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dexcare-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.dexcarehealth.com/home/support
- group: start
  href: https://artifacts.apis.io/dexcare/sandbox/dexcare-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dexcare-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dexcare/conformance/dexcare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dexcare-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://dexcare.com/privacy-policy/
- group: operate
  href: https://artifacts.apis.io/dexcare/changelog/dexcare-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dexcare-changelog.yml
- group: agent
  href: https://artifacts.apis.io/dexcare/llms/dexcare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dexcare-llms.txt
- group: auth
  href: https://artifacts.apis.io/dexcare/security/dexcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dexcare-domain-security.yml
- group: design
  href: https://artifacts.apis.io/dexcare/data-model/dexcare-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dexcare-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dexcare/rate-limits/dexcare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dexcare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dexcare/plans/dexcare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dexcare-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/dexcare/mcp/dexcare-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dexcare-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dexcare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/dexcare/terms/dexcare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dexcare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dexcare/privacy/dexcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dexcare-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/dexcare/deprecation/dexcare-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/dexcare-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/dexcare/eligibility/dexcare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dexcare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dexcare/ai-preferences/dexcare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dexcare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dexcare/data-license/dexcare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dexcare-data-license.yml
created: '2026-07-17'
description: 'DexCare is a healthcare navigation and care-orchestration platform, launched from within Providence Health, that connects patients to available care across fragmented health systems while helping providers fill capacity and reduce wait times. Its products span Search & Schedule, Virtual On Demand, Provider Data Management (PDM+), Optimize AI, and Acquire. DexCare publishes six OpenAPI definitions on its own developer portal covering 27 operations across the Visit Service, Visit Booking, Care Options, Slots Availability, Omni Search and Provider Data Management services, alongside prose references for the Patient and Reporting APIs and native iOS, Android and JavaScript SDKs. There is no shared base URL: every health system is provisioned its own UAT and production hosts, and the published specifications use templated or per-tenant servers. Public directory, availability and search endpoints are open, while PHI/PII endpoints require an OAuth 2.0-issued JWT bearer token and server-to-server
  services require a DexCare-issued x-api-key. DexCare operates as a HIPAA business associate. This profile was enriched from DexCare''s public developer surface as part of the API Evangelist network (originally surfaced as an ICONIQ Capital portfolio lead).'
finops:
- has_sources: true
  method: derived
  name: DexCare Finops
  primary_unit: ''
  service_category: ''
  slug: dexcare-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dexcare.png
layout: provider
modified: '2026-08-15'
name: DexCare
nav: Providers
network: true
overview: 'DexCare publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Assignmentqualifiers API, External API, Modalities API, and 17 more. Tagged areas include Company, Healthcare, Health IT, Patient Access, and Scheduling.


  The DexCare catalog on APIs.io includes 1 Spectral governance ruleset.


  DexCare''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 34 more developer resources.'
plans:
- name: DexCare Plans Pricing
  plan_count: 0
  slug: dexcare-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: DexCare Rate Limits
  slug: dexcare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: DexCare API Rules
  rule_count: 63
  severity_counts:
    error: 44
    hint: 0
    info: 9
    warn: 10
  slug: dexcare-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.4
  coverage:
    artifact_dirs: 37
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 57.2
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 31.0
  previous_composite: 52.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 47.4
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dexcare/dexcare-2026-07-25T211834.png
security:
- kind: authentication
  name: DexCare Authentication
  slug: dexcare-authentication
  summary_line: oauth2/http/apiKey/none · 7 schemes
- kind: domain-security
  name: DexCare Domain Security
  slug: dexcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: dexcare-create-virtual-visit
  slug: dexcare-create-virtual-visit
  url: https://artifacts.apis.io/dexcare/skills/dexcare-create-virtual-visit.md
- name: dexcare-export-provider-data
  slug: dexcare-export-provider-data
  url: https://artifacts.apis.io/dexcare/skills/dexcare-export-provider-data.md
- name: dexcare-find-and-book-in-person-care
  slug: dexcare-find-and-book-in-person-care
  url: https://artifacts.apis.io/dexcare/skills/dexcare-find-and-book-in-person-care.md
- name: dexcare-omni-search-care
  slug: dexcare-omni-search-care
  url: https://artifacts.apis.io/dexcare/skills/dexcare-omni-search-care.md
slug: dexcare
tags:
- Company
- Healthcare
- Health IT
- Patient Access
- Scheduling
- Virtual Care
- Telehealth
- Care Navigation
- Provider Data
- Search
- SDK
website: https://dexcare.com/
---
