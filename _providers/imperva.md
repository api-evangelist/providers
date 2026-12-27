---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 262
  human_in_the_loop: 8
  name: Imperva Agentic Access
  operation_count: 414
  slug: imperva-agentic-access
  summary_line: 414 operations · 262 acting · 8 human-in-the-loop
api_count: 2
apis:
- description: 'API for managing Imperva''s API security product, providing visibility into API traffic, detection of API vulnerabilities and threats, and enforcement of API access policies. Integrates with cloud WAF '
  name: Imperva API Security
  slug: api-security
- description: API for managing Imperva's Data Security Fabric (DSF) product, enabling automated deployment and configuration of data security monitoring, auditing, and analytics across cloud and on-premises data re
  name: Imperva Data Security Fabric API
  slug: data-security-fabric-api
- baseURL: https://api.imperva.com
  baseurl_source: declared
  description: Add, delete, and modify accounts. Get account details.
  name: Imperva Account Management API
  slug: imperva-account-management-api
- baseURL: https://api.imperva.com
  baseurl_source: declared
  description: The Administration API from Imperva — 8 operation(s) for administration.
  name: Imperva Administration API
  slug: imperva-administration-api
- baseURL: https://api.imperva.com
  baseurl_source: declared
  description: The Auth API from Imperva — 2 operation(s) for auth.
  name: Imperva Auth API
  slug: imperva-auth-api
- baseURL: https://api.imperva.com
  baseurl_source: declared
  description: The Conf API from Imperva — 126 operation(s) for conf.
  name: Imperva Conf API
  slug: imperva-conf-api
- baseURL: https://api.imperva.com
  baseurl_source: declared
  description: Generate dummy notifications to test system alerts.
  name: Imperva DDoS for Networks Test Alerts API
  slug: imperva-ddos-for-networks-test-alerts-api
- baseURL: https://api.imperva.com
  baseurl_source: declared
  description: Manage IP Protection over TCP/IP settings.
  name: Imperva DDoS Protection for Individual IPs API
  slug: imperva-ddos-protection-for-individual-ips-api
- baseURL: https://api.imperva.com
  baseurl_source: declared
  description: The Experimental API from Imperva — 24 operation(s) for experimental.
  name: Imperva Experimental API
  slug: imperva-experimental-api
- baseURL: https://api.imperva.com
  baseurl_source: declared
  description: Implement integrations with the Imperva service.
  name: Imperva Integrations API
  slug: imperva-integrations-api
- baseURL: https://api.imperva.com
  baseurl_source: declared
  description: Provision Login Protect users and configure protected pages.
  name: Imperva Login Protect API
  slug: imperva-login-protect-api
- baseURL: https://api.imperva.com
  baseurl_source: declared
  description: The Management API from Imperva — 2 operation(s) for management.
  name: Imperva Management API
  slug: imperva-management-api
- baseURL: https://api.imperva.com
  baseurl_source: declared
  description: Add, remove, and update sites.
  name: Imperva Site Management API
  slug: imperva-site-management-api
- baseURL: https://api.imperva.com
  baseurl_source: declared
  description: The Status API from Imperva — 1 operation(s) for status.
  name: Imperva Status API
  slug: imperva-status-api
- baseURL: https://api.imperva.com
  baseurl_source: declared
  description: Retrieve traffic statistics and logs for sites or accounts.
  name: Imperva Traffic Statistics and Logs API
  slug: imperva-traffic-statistics-and-logs-api
artifact_total: 44
collections:
- collection_type: open
  name: Cloud Application Security Account Management API
  slug: open-imperva-account-management-api
- collection_type: open
  name: Cloud Application Security Account Management Administration API
  slug: open-imperva-administration-api
- collection_type: open
  name: Cloud Application Security Account Management Auth API
  slug: open-imperva-auth-api
- collection_type: open
  name: Cloud Application Security Account Management Conf API
  slug: open-imperva-conf-api
- collection_type: open
  name: Cloud Application Security Account Management DDoS for Networks Test Alerts API
  slug: open-imperva-ddos-for-networks-test-alerts-api
- collection_type: open
  name: Cloud Application Security Account Management DDoS Protection for Individual IPs API
  slug: open-imperva-ddos-protection-for-individual-ips-api
- collection_type: open
  name: Cloud Application Security Account Management Experimental API
  slug: open-imperva-experimental-api
- collection_type: open
  name: Cloud Application Security Account Management Integrations API
  slug: open-imperva-integrations-api
- collection_type: open
  name: Cloud Application Security Account Management Login Protect API
  slug: open-imperva-login-protect-api
- collection_type: open
  name: Cloud Application Security Account Management API
  slug: open-imperva-management-api
- collection_type: open
  name: Cloud Application Security Account Management Site Management API
  slug: open-imperva-site-management-api
- collection_type: open
  name: Cloud Application Security Account Management Status API
  slug: open-imperva-status-api
- collection_type: open
  name: Cloud Application Security Account Management Traffic Statistics and Logs API
  slug: open-imperva-traffic-statistics-and-logs-api
common:
- group: other
  href: https://artifacts.apis.io/imperva/capabilities/imperva-capability-edges.yml
  title: Imperva Business Capability Map
  type: CapabilityMap
  url: capabilities/imperva-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/imperva/vendor-facets/imperva-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/imperva-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/imperva/agentic-access/imperva-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/imperva-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/imperva/security/imperva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imperva-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/imperva/authentication/imperva-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imperva-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.imperva.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.imperva.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/imperva
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/imperva
- group: other
  title: ''
  type: X
  url: https://x.com/imperva
- group: company
  title: ''
  type: Blog
  url: https://www.imperva.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.imperva.com/products/plans/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.imperva.com
- group: commercial
  href: https://artifacts.apis.io/imperva/plans/imperva-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imperva-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/imperva/rate-limits/imperva-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/imperva-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/imperva/finops/imperva-finops.yml
  title: ''
  type: FinOps
  url: finops/imperva-finops.yml
- group: design
  href: https://artifacts.apis.io/imperva/vocabulary/imperva-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imperva-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/imperva/json-ld/imperva-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/imperva-context.jsonld
created: '2026-06-12'
description: Imperva (a Thales company) is a cybersecurity company providing cloud-based and on-premises application security, data security, and network security solutions. Their developer APIs cover cloud WAF management, DDoS protection, API security, advanced bot protection, and data security fabric for enterprises. Developers can manage sites, policies, configurations, and analytics programmatically via REST APIs authenticated with API keys. Imperva also provides a Python SDK (imperva-sdk) for the SecureSphere on-premises MX platform, a Terraform provider for infrastructure-as-code provisioning, and a CLI for orchestration and automation workflows.
examples:
- key_count: 8
  name: Imperva Account Example
  slug: imperva-account-example
- key_count: 3
  name: Imperva Api Result Example
  slug: imperva-api-result-example
- key_count: 8
  name: Imperva Site Add Example
  slug: imperva-site-add-example
finops:
- has_sources: true
  method: generated
  name: Imperva Finops
  primary_unit: ''
  service_category: Security
  slug: imperva-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/imperva.png
json_schemas:
- name: account
  property_count: 13
  slug: imperva-account
- name: accounts
  property_count: 13
  slug: imperva-accounts
- name: ApiResult
  property_count: 3
  slug: imperva-apiresult
- name: ApiResultAccountStatus
  property_count: 4
  slug: imperva-apiresultaccountstatus
- name: ApiResultListUsers
  property_count: 4
  slug: imperva-apiresultlistusers
jsonld:
- class_count: 15
  name: Imperva Context
  property_count: 25
  slug: imperva-context
layout: provider
modified: '2026-06-12'
name: Imperva
nav: Providers
network: true
overview: 'Imperva publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account Management API, Administration API, Auth API, and 12 more. Tagged areas include Security, Cybersecurity, WAF, DDoS Protection, and API Security.


  The Imperva catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Imperva''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Imperva Plans Pricing
  plan_count: 7
  slug: imperva-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 4
  name: Imperva Rate Limits
  slug: imperva-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Imperva — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: imperva-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 33.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.64
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 56.9
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/imperva/imperva-2026-06-20T183300.png
security:
- kind: authentication
  name: Imperva Authentication
  slug: imperva-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Imperva Domain Security
  slug: imperva-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: imperva
tags:
- Security
- Cybersecurity
- WAF
- DDoS Protection
- API Security
- Bot Management
- Data Security
- Cloud Security
website: https://www.imperva.com
---
