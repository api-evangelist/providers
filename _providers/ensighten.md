---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 27.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://manage-api.ensighten.com
  baseurl_source: declared
  description: Requests using a username and password for authentication follow the Resource Owner Password Flow of the OAuth 2.0 specification. API Request Once a token has been retrieved using the /auth/token proc
  name: Ensighten Authentication API
  slug: ensighten-authentication-api
- baseURL: https://manage-api.ensighten.com
  baseurl_source: declared
  description: CRUD operations with Conditions. Important Condition specific fields Field Description Valid Values id The condition id name The name of the condition A name up to 255 characters conditionValues Crite
  name: Ensighten Conditions API
  slug: ensighten-conditions-api
- baseURL: https://manage-api.ensighten.com
  baseurl_source: declared
  description: 'CRUD operations with Data Definitions. Data Definitions specific fields Field Required Description Valid Values name Y The name of the definition A name up to 255 characters collection Y The name for '
  name: Ensighten Data Definitions API
  slug: ensighten-data-definitions-api
- baseURL: https://manage-api.ensighten.com
  baseurl_source: declared
  description: CRUD operations with Deployments. Important Deployment specific fields Field Description Valid Values id The deployment id name The name of the deployment A name up to 255 characters spaceId The id of
  name: Ensighten Deployments API
  slug: ensighten-deployments-api
- baseURL: https://manage-api.ensighten.com
  baseurl_source: declared
  description: CRUD operations with Event Definitions. Event Definition specific fields Field Description Valid Values name The name of the definition A name up to 255 characters type Indicates the type of the event
  name: Ensighten Event Definitions API
  slug: ensighten-event-definitions-api
- baseURL: https://manage-api.ensighten.com
  baseurl_source: declared
  description: Operations specific to Git enabled spaces. Git specific fields Field Description Valid Values commitId Commit ID A SHA-1 hash, 40 characters long
  name: Ensighten GIT API
  slug: ensighten-git-api
- baseURL: https://manage-api.ensighten.com
  baseurl_source: declared
  description: CRUD operations with Labels. Label specific fields Field Description Valid Values key The key of the label A string up to 128 characters. Should only contain alphanumerics (a-z, A-Z, 0-9), periods, +,
  name: Ensighten Labels API
  slug: ensighten-labels-api
- baseURL: https://manage-api.ensighten.com
  baseurl_source: declared
  description: CRUD operations with Publish Paths. For further details or guidance on configuring Publish Path settings, please consult our Help Center article available here. Publish Path specific fields Field Requ
  name: Ensighten Publish Paths API
  slug: ensighten-publish-paths-api
- baseURL: https://manage-api.ensighten.com
  baseurl_source: declared
  description: CRUD operations with Roles. Role specific fields Field Description Valid Values name Unique identifier for the role Up to 255 characters; Role name should only contain alphanumerics (a-z, A-Z, 0-9), p
  name: Ensighten Roles API
  slug: ensighten-roles-api
- baseURL: https://manage-api.ensighten.com
  baseurl_source: declared
  description: SCIM2 (System for Cross-domain Identity Management) is a specification that automates user and group identity provisioning across cloud-based applications and services using SSO and Identity Providers
  name: Ensighten SCIM 2.0 API
  slug: ensighten-scim-2-0-api
- baseURL: https://manage-api.ensighten.com
  baseurl_source: declared
  description: CRUD operations with Spaces. Space specific fields Field Required Description Valid Values name Y The name of the space A name up to 255 characters publishPaths Y A list of either existing paths (prov
  name: Ensighten Spaces API
  slug: ensighten-spaces-api
- baseURL: https://manage-api.ensighten.com
  baseurl_source: declared
  description: 'Retrieve TDN job information JSON Schema Conforms to JSON schema draft v4 specifications { "$schema": "http://json-schema.org/draft-04/schema#", "description": "Get job response", "type": "object", "p'
  name: Ensighten TDN API
  slug: ensighten-tdn-api
- baseURL: https://manage-api.ensighten.com
  baseurl_source: declared
  description: CRUD operations with Users. User specific fields Field Description Valid Values username Unique identifier for the user Up to 255 characters; cannot include <, >, :, ~, +, or spaces firstName User's f
  name: Ensighten Users API
  slug: ensighten-users-api
artifact_total: 23
common:
- group: operate
  href: https://artifacts.apis.io/ensighten/rate-limits/ensighten-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ensighten-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://cheq.ai/blog/feed/
- group: other
  href: https://artifacts.apis.io/ensighten/overlays/ensighten-manage-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ensighten-manage-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://cheq.ai/ensighten/
- group: start
  title: ''
  type: Login
  url: https://manage.ensighten.com/
- group: operate
  title: ''
  type: Support
  url: https://help.ensighten.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.ensighten.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://cheq.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cheq.ai/cheq-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cheq.ai/website-privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://cheq.ai/trust/
- group: auth
  title: ''
  type: Compliance
  url: https://cheq.ai/trust/
- group: auth
  href: https://artifacts.apis.io/ensighten/security/ensighten-trust-center.yml
  title: Ensighten Trust Center (artifact)
  type: TrustCenter
  url: security/ensighten-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ensighten/security/ensighten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ensighten-domain-security.yml
- group: docs
  title: Ensighten Manage API reference
  type: Documentation
  url: https://manageexternalapi.docs.apiary.io/
- group: docs
  title: ''
  type: APIReference
  url: https://manageexternalapi.docs.apiary.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.ensighten.com/hc/en-us/sections/22957479812369
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ensighten
- group: build
  href: https://artifacts.apis.io/ensighten/packages/ensighten-packages.yml
  title: ''
  type: Packages
  url: packages/ensighten-packages.yml
- group: build
  href: https://artifacts.apis.io/ensighten/packages/ensighten-packages.yml
  title: First-party npm packages (React Native bridges to the native mobile SDKs)
  type: SDKs
  url: packages/ensighten-packages.yml
- group: design
  href: https://artifacts.apis.io/ensighten/conformance/ensighten-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ensighten-conformance.yml
- group: design
  href: https://artifacts.apis.io/ensighten/lifecycle/ensighten-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ensighten-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ensighten/lifecycle/ensighten-lifecycle.yml
  title: Bootstrap Version Support Policy (V1-V8 deprecated)
  type: Deprecation
  url: lifecycle/ensighten-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/ensighten/plans/ensighten-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ensighten-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ensighten/changelog/ensighten-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ensighten-changelog.yml
- group: agent
  href: https://artifacts.apis.io/ensighten/llms/ensighten-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ensighten-llms.txt
- group: agent
  href: https://artifacts.apis.io/ensighten/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ensighten/data-model/ensighten-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ensighten-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/ensighten/terms/ensighten-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ensighten-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ensighten/compliance/ensighten-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ensighten-compliance.yml
- group: other
  href: https://artifacts.apis.io/ensighten/eligibility/ensighten-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ensighten-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ensighten/ai-preferences/ensighten-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ensighten-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ensighten/data-license/ensighten-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ensighten-data-license.yml
created: '2026-07-17'
description: 'Ensighten is an enterprise tag management, data governance, and client-side website security platform. It gives digital, marketing, and privacy teams centralized control over the third-party tags, scripts, and vendor code that run on their web and mobile properties, enforcing consent and privacy rules (GDPR, CCPA) at the point of data collection. The platform combines server- and client-side tag management, malicious-script and data-leakage detection (client-side security), and consent management. Ensighten was acquired by CHEQ (CHEQ AI Technologies Ltd.) and is now delivered as part of CHEQ''s Control & Compliance / Go-to-Market Security suite; the ensighten.com domain 301-redirects to cheq.ai. This company profile was surfaced as an Insight Partners portfolio lead and enriched by the API Evangelist pipeline. Ensighten does publish a public REST contract: the Ensighten Manage API, documented as an API Blueprint at manageexternalapi.docs.apiary.io and served in production from
  manage-api.ensighten.com. It covers 66 operations across Spaces, Publish Paths, Deployments, Conditions, Data Definitions, Event Definitions, Labels, Users, Roles, SCIM 2.0 user/group provisioning, Git-enabled spaces, and TDN jobs. Authentication is either an X-API-Key API key or an OAuth 2.0 Resource Owner Password Credentials bearer token from /auth/token.'
finops:
- has_sources: true
  method: derived
  name: Ensighten Finops
  primary_unit: ''
  service_category: ''
  slug: ensighten-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ensighten.png
layout: provider
modified: '2026-10-06'
name: Ensighten
nav: Providers
network: true
overview: 'Ensighten publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Authentication API, Conditions API, Data Definitions API, and 10 more. Tagged areas include Company, Cybersecurity, Tag Management, Data Governance, and Client-Side Security.


  The Ensighten catalog on APIs.io includes 1 Spectral governance ruleset.


  Ensighten''s developer surface includes support, engineering blog, documentation, API reference, getting-started guide, changelog, and 27 more developer resources.'
plans:
- name: Ensighten Plans Pricing
  plan_count: 0
  slug: ensighten-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Ensighten Rate Limits
  slug: ensighten-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Ensighten API Rules
  rule_count: 62
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 6
  slug: ensighten-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 15.1
      score: 23.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.06
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 21.7
    developer_ergonomics: 54.1
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 44.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 14
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ensighten/ensighten-2026-07-25T213419.png
security:
- kind: authentication
  name: Ensighten Authentication
  slug: ensighten-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Ensighten Domain Security
  slug: ensighten-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ensighten Trust Center
  slug: ensighten-trust-center
  summary_line: SOC 2 Type II, ISO 27001, ISO 27701, ISO 42001, CSA STAR Level 1, GDPR, CCPA
skill_count: 3
skills:
- name: ensighten-manage-a-deployment
  slug: ensighten-manage-a-deployment
  url: https://artifacts.apis.io/ensighten/skills/ensighten-manage-a-deployment.md
- name: ensighten-provision-users-scim
  slug: ensighten-provision-users-scim
  url: https://artifacts.apis.io/ensighten/skills/ensighten-provision-users-scim.md
- name: ensighten-publish-a-space
  slug: ensighten-publish-a-space
  url: https://artifacts.apis.io/ensighten/skills/ensighten-publish-a-space.md
slug: ensighten
tags:
- Company
- Cybersecurity
- Tag Management
- Data Governance
- Client-Side Security
- Consent Management
- Privacy Compliance
- Marketing Technology
website: https://cheq.ai/ensighten/
---
