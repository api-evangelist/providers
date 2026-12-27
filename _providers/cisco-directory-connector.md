---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Cisco Directory Connector Agentic Access
  operation_count: 12
  slug: cisco-directory-connector-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- description: SCIM 2.0 endpoints used by identity providers such as Microsoft Entra (Azure AD) and Okta to provision users and groups into Webex as an alternative to the on-premises Directory Connector.
  name: Webex SCIM 2.0 Provisioning
  slug: webex-scim
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Groups API from Cisco Directory Connector — 3 operation(s) for groups.
  name: Cisco Directory Connector Groups API
  slug: cisco-directory-connector-groups-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Organizations API from Cisco Directory Connector — 1 operation(s) for organizations.
  name: Cisco Directory Connector Organizations API
  slug: cisco-directory-connector-organizations-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The People API from Cisco Directory Connector — 2 operation(s) for people.
  name: Cisco Directory Connector People API
  slug: cisco-directory-connector-people-api
artifact_total: 18
collections:
- collection_type: open
  name: Cisco Directory Connector Management API (via Webex People & ) Groups API
  slug: open-cisco-directory-connector-groups-api
- collection_type: open
  name: Cisco Directory Connector Management API (via Webex People & ) Groups Organizations API
  slug: open-cisco-directory-connector-organizations-api
- collection_type: open
  name: Cisco Directory Connector Management API (via Webex & ) Groups People API
  slug: open-cisco-directory-connector-people-api
- collection_type: open
  name: Cisco Directory Connector Management API (via Webex People & Groups)
  slug: open-cisco-directory-connector
common:
- group: company
  title: ''
  type: Website
  url: https://help.webex.com/en-us/article/nivpu1g/Deployment-Guide-for-Cisco-Directory-Connector
- group: design
  href: https://artifacts.apis.io/cisco-directory-connector/rules/cisco-directory-connector-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-directory-connector-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco-directory-connector/vocabulary/cisco-directory-connector-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-directory-connector-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cisco-directory-connector/data-model/cisco-directory-connector-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-directory-connector-data-model.yml
- group: design
  href: https://artifacts.apis.io/cisco-directory-connector/conventions/cisco-directory-connector-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-directory-connector-conventions.yml
- group: design
  href: https://artifacts.apis.io/cisco-directory-connector/lifecycle/cisco-directory-connector-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-directory-connector-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cisco-directory-connector/conformance/cisco-directory-connector-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-directory-connector-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cisco-directory-connector/well-known/cisco-directory-connector-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-directory-connector-www-security.txt
- group: agent
  href: https://artifacts.apis.io/cisco-directory-connector/well-known/cisco-directory-connector-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-directory-connector-well-known.yml
- group: other
  href: https://artifacts.apis.io/cisco-directory-connector/hosts/cisco-directory-connector-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-directory-connector-hosts.yml
- group: other
  href: https://artifacts.apis.io/cisco-directory-connector/vendors/cisco-directory-connector-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-directory-connector-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/
- group: commercial
  href: https://artifacts.apis.io/cisco-directory-connector/plans/cisco-directory-connector-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-directory-connector-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cisco-directory-connector/rate-limits/cisco-directory-connector-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-directory-connector-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-directory-connector/finops/cisco-directory-connector-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-directory-connector-finops.yml
- group: other
  href: https://artifacts.apis.io/cisco-directory-connector/capabilities/cisco-directory-connector-capability-edges.yml
  title: Cisco Directory Connector Business Capability Map
  type: CapabilityMap
  url: capabilities/cisco-directory-connector-capability-edges.yml
- group: other
  title: Webex
  type: ParentCompany
  url: https://apis.io/providers/webex/
- group: agent
  href: https://artifacts.apis.io/cisco-directory-connector/agentic-access/cisco-directory-connector-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-directory-connector-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cisco-directory-connector/security/cisco-directory-connector-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-directory-connector-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cisco-directory-connector/authentication/cisco-directory-connector-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-directory-connector-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.webex.com
- group: start
  title: ''
  type: Console
  url: https://admin.webex.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.webex.com/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developer.webex.com/docs/integrations
- group: operate
  title: ''
  type: StatusPage
  url: https://status.webex.com
- group: company
  title: ''
  type: Blog
  url: https://developer.webex.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.webex.com
- group: other
  title: ''
  type: Downloads
  url: https://help.webex.com/en-us/article/nivpu1g/Deployment-Guide-for-Cisco-Directory-Connector
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/terms-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: design
  href: https://artifacts.apis.io/cisco-directory-connector/json-ld/cisco-directory-connector-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-directory-connector-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/cisco-directory-connector/terms/cisco-directory-connector-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cisco-directory-connector-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cisco-directory-connector/privacy/cisco-directory-connector-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cisco-directory-connector-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cisco-directory-connector/eligibility/cisco-directory-connector-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cisco-directory-connector-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cisco-directory-connector/ai-preferences/cisco-directory-connector-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cisco-directory-connector-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-directory-connector/data-license/cisco-directory-connector-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cisco-directory-connector-data-license.yml
created: '2024-01-01'
description: The Cisco Directory Connector is an on-premises Windows service that synchronizes users and groups from a corporate directory (typically Microsoft Active Directory or LDAP) into Cisco Webex Control Hub. It supports full and incremental sync, attribute mapping, dry-run preview, and scheduled jobs. Programmatic management is via the related Webex People, Groups, and Organizations APIs in Control Hub; modern deployments increasingly use SCIM 2.0 provisioning from identity providers (Azure AD, Okta) as an alternative to the on-premises connector.
finops:
- has_sources: false
  method: generated
  name: Cisco Directory Connector Finops
  primary_unit: request
  service_category: API
  slug: cisco-directory-connector-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cisco-directory-connector.png
json_schemas:
- name: Group
  property_count: 8
  slug: cisco-directory-connector-group
- name: Person
  property_count: 14
  slug: cisco-directory-connector-person
jsonld:
- class_count: 1
  name: Cisco Directory Connector Context
  property_count: 4
  slug: cisco-directory-connector-context
layout: provider
modified: '2026-08-19'
name: Cisco Directory Connector
nav: Providers
network: true
overview: 'Cisco Directory Connector publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Groups API, Organizations API, People API, and 1 more. Tagged areas include Active Directory, Directory, Enterprise, Identity and Access Management, and LDAP.


  The Cisco Directory Connector catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cisco Directory Connector''s developer surface includes documentation, authentication, developer portal, developer console, getting-started guide, engineering blog, support, and 29 more developer resources.'
plans:
- name: Cisco Directory Connector Plans Pricing
  plan_count: 3
  slug: cisco-directory-connector-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Cisco Directory Connector Rate Limits
  slug: cisco-directory-connector-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Cisco Directory Connector API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: cisco-directory-connector-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.07
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 51.2
    discoverability: 76.8
    operational_transparency: 16.7
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cisco-directory-connector/cisco-directory-connector-2026-06-20T174400.png
security:
- kind: authentication
  name: Cisco Directory Connector Authentication
  slug: cisco-directory-connector-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cisco Directory Connector Domain Security
  slug: cisco-directory-connector-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cisco-directory-connector
tags:
- Active Directory
- Directory
- Enterprise
- Identity and Access Management
- LDAP
- Provisioning
- SCIM
- Synchronization
website: https://help.webex.com/en-us/article/nivpu1g/Deployment-Guide-for-Cisco-Directory-Connector
---
