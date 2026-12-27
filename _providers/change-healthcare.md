---
access_model:
  confidence: high
  label: Contact Sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - https://developer.optum.com/eligibilityandclaims/docs/create-a-sandbox-account
  - '{''url'': ''https://www.changehealthcare.com'', ''status'': 301, ''note'': ''declared website redirects to https://business.optum.com/en/?src=chc — a different registrable domain (changehealthcare.com -> optum.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JSON-over-REST front end to the HIPAA X12 EDI transaction set — 270/271 eligibility, 276/277 claim status, 837P/837I claim submission and validation, 835/277 claims responses and reports, 278 prior au
  name: Change Healthcare Medical Network API
  slug: change-healthcare-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/change-healthcare/rules/change-healthcare-rules.yml
  title: ''
  type: Spectral
  url: rules/change-healthcare-rules.yml
- group: design
  href: https://artifacts.apis.io/change-healthcare/json-ld/change-healthcare-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/change-healthcare-context.jsonld
- group: design
  href: https://artifacts.apis.io/change-healthcare/vocabulary/change-healthcare-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/change-healthcare-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/change-healthcare/data-model/change-healthcare-data-model.yml
  title: ''
  type: DataModel
  url: data-model/change-healthcare-data-model.yml
- group: operate
  href: https://artifacts.apis.io/change-healthcare/changelog/change-healthcare-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/change-healthcare-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://community.optum.com/HigherLogic/Security/OIDC/SignIn.aspx?ReturnUrl=https%3a%2f%2fcommunity.optum.com%2fhome
- group: docs
  title: ''
  type: APIReference
  url: https://developer.optum.com/billing/reference
- group: auth
  href: https://artifacts.apis.io/change-healthcare/scopes/change-healthcare-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/change-healthcare-scopes.yml
- group: auth
  href: https://artifacts.apis.io/change-healthcare/security/change-healthcare-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/change-healthcare-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/change-healthcare/authentication/change-healthcare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/change-healthcare-authentication.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.optum.com/apitools/docs/getting-started
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.optum.com/eligibilityandclaims/docs/api-urls
- group: agent
  href: https://artifacts.apis.io/change-healthcare/well-known/change-healthcare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/change-healthcare-well-known.yml
- group: other
  href: https://artifacts.apis.io/change-healthcare/hosts/change-healthcare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/change-healthcare-hosts.yml
- group: build
  href: https://artifacts.apis.io/change-healthcare/integrations/change-healthcare-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/change-healthcare-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/change-healthcare/vendors/change-healthcare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/change-healthcare-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://business.optum.com/en/support/portals.html
- group: company
  title: ''
  type: Website
  url: https://business.optum.com
- group: commercial
  href: https://artifacts.apis.io/change-healthcare/plans/change-healthcare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/change-healthcare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/change-healthcare/rate-limits/change-healthcare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/change-healthcare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/change-healthcare/finops/change-healthcare-finops.yml
  title: ''
  type: FinOps
  url: finops/change-healthcare-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.optum.com/
- group: operate
  title: Live on a changehealthcare.com host; CNAMEs into Atlassian Statuspage and serves a machine-readable /api/v2/summary.json. Branded "Optum Solutions".
  type: StatusPage
  url: https://status.changehealthcare.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.optum.com/en/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.optum.com/en/privacy-policy.html
- group: agent
  href: https://artifacts.apis.io/change-healthcare/llms/change-healthcare-llms.txt
  title: Served verbatim at https://www.changehealthcare.com/llms.txt (HTTP 200, text/plain). It is an AI-usage POLICY, not a docs index — every usage class is marked disallowed.
  type: LLMsTxt
  url: llms/change-healthcare-llms.txt
- group: design
  href: https://artifacts.apis.io/change-healthcare/lifecycle/change-healthcare-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/change-healthcare-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/change-healthcare/conformance/change-healthcare-conformance.yml
  title: Zero first-party SDKs. The three RubyGems recorded are customer-written wrappers, so no SDKs pointer is emitted.
  type: Conformance
  url: conformance/change-healthcare-conformance.yml
- group: auth
  href: https://artifacts.apis.io/change-healthcare/security/change-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/change-healthcare-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/change-healthcare
created: '2026-04-19'
description: 'Change Healthcare was one of the largest healthcare technology and clearinghouse companies in the United States, moving eligibility, claim, remittance and prior-authorization transactions between providers and payers over X12 EDI. UnitedHealth Group acquired it in October 2022 and folded it into Optum, and the brand has since been retired: www.changehealthcare.com redirects to business.optum.com, developers.changehealthcare.com redirects path-for-path to developer.optum.com, and the apis.changehealthcare.com API gateway is decommissioned and documented by Optum as "an old domain and no longer supported". The Change Healthcare Medical Network APIs — Eligibility v3, Professional Claims v3, Institutional Claims v1, Claim Status v2, Claims Responses and Reports v2, Attachments, PayerList v1 and Prior Authorization v1 — are still operated and documented, but on Optum infrastructure and under Optum hosts.'
finops:
- has_sources: true
  method: generated
  name: Change Healthcare Finops
  primary_unit: ''
  service_category: Healthcare / Data Exchange
  slug: change-healthcare-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/change-healthcare.png
jsonld:
- class_count: 6
  name: Change Healthcare Context
  property_count: 7
  slug: change-healthcare-context
layout: provider
modified: '2026-08-15'
name: Change Healthcare
nav: Providers
network: true
overview: 'Change Healthcare is listed with 1 API on the [APIs.io](https://apis.io/) network: Medical Network API. Tagged areas include Healthcare, Technology, Analytics, EDI, and Claims.


  The Change Healthcare catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Change Healthcare''s developer surface includes changelog, API reference, authentication, getting-started guide, support, and 25 more developer resources.'
plans:
- name: Change Healthcare Plans Pricing
  plan_count: 0
  slug: change-healthcare-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Change Healthcare Rate Limits
  slug: change-healthcare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Change Healthcare API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: change-healthcare-rules
scopes:
- name: Change Healthcare Scopes
  scope_count: 5
  slug: change-healthcare-scopes
  summary_line: 5 scopes · clientCredentials
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.39
      facet: regulatory
      mean: 16.6
      score: 39.2
      weight: 0.15
    base: 38.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.69
  coverage:
    artifact_dirs: 29
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 14.7
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 41.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 39.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/change-healthcare/change-healthcare-2026-06-20T174215.png
security:
- kind: authentication
  name: Change Healthcare Authentication
  slug: change-healthcare-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Change Healthcare Domain Security
  slug: change-healthcare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Change Healthcare Vulnerability Disclosure
  slug: change-healthcare-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: change-healthcare
tags:
- Healthcare
- Technology
- Analytics
- EDI
- Claims
- Eligibility
- Clearinghouse
- Revenue Cycle Management
- Prior Authorization
website: https://business.optum.com
---
