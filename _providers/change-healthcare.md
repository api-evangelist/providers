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
    auth_clarity: false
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: JSON-over-REST front end to the HIPAA X12 EDI transaction set — 270/271 eligibility, 276/277 claim status, 837P/837I claim submission and validation, 835/277 claims responses and reports, 278 prior au
  name: Change Healthcare Medical Network API
  slug: change-healthcare-api
artifact_total: 5
common:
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
  url: https://www.changehealthcare.com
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
  title: ''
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
  title: ''
  type: LLMsTxt
  url: llms/change-healthcare-llms.txt
- group: design
  href: https://artifacts.apis.io/change-healthcare/lifecycle/change-healthcare-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/change-healthcare-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/change-healthcare/conformance/change-healthcare-conformance.yml
  title: ''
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
coverage:
  checked: '2026-08-15'
  detail: Change Healthcare no longer operates a developer surface of its own — UnitedHealth Group absorbed it into Optum, www.changehealthcare.com 301s to business.optum.com, developers.changehealthcare.com 301s to developer.optum.com, and Optum's own documentation tells integrators "Do not use the https://apis.changehealthcare.com as it is an old domain and no longer supported"; the surviving Medical Network API contracts are served from apigw.optum.com and are catalogued under all/optum rather than duplicated here.
  evidence:
  - status: 301
    url: https://www.changehealthcare.com/
  - status: 301
    url: https://developers.changehealthcare.com/
  - status: 400
    url: https://apis.changehealthcare.com/openapi.json
  - status: 0
    url: https://api.changehealthcare.com/
  - status: 200
    url: https://developer.optum.com/eligibilityandclaims/docs/api-urls
  reason: defunct
  state: none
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
layout: provider
modified: '2026-08-15'
name: Change Healthcare
nav: Providers
network: true
overview: 'Change Healthcare is listed with 1 API on the [APIs.io](https://apis.io/) network: Medical Network API. Tagged areas include Healthcare, Technology, Analytics, EDI, and Claims.


  Change Healthcare''s developer surface includes support and 18 more developer resources.'
plans:
- name: Change Healthcare Plans Pricing
  plan_count: 0
  slug: change-healthcare-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Change Healthcare Rate Limits
  slug: change-healthcare-rate-limits
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 16.6
      score: 11.4
      weight: 0.15
    base: 28.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.21
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.6
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 26.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 11.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/change-healthcare/change-healthcare-2026-06-20T174215.png
security:
- kind: domain-security
  name: Change Healthcare Domain Security
  slug: change-healthcare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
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
website: https://www.changehealthcare.com
---
