---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.functionhealth.com
  baseurl_source: spec
  description: Authenticated member web and mobile dashboard for viewing 100+ lab biomarkers, trends across testing rounds, clinician notes, biological age, and a personalized action plan. There is no documented pub
  name: Function Health Member Dashboard
  slug: function-health-member-dashboard
- baseURL: https://www.functionhealth.com
  baseurl_source: spec
  description: Member-initiated PDF export of lab results from the documents area of the dashboard. This is a manual download for data portability, not a programmatic API; third-party trackers import the resulting P
  name: Function Health Results Export
  slug: function-health-results-export
- baseURL: https://www.functionhealth.com
  baseurl_source: spec
  description: In-product Connected Apps let members link supported consumer health services (e.g. wearables and Apple Health) to sync data into Function. These are pre-built, member-authorized integrations configur
  name: Function Health Connected Apps
  slug: function-health-connected-apps
- baseURL: https://www.functionhealth.com
  baseurl_source: spec
  description: An opt-in app within ChatGPT through which a member can authorize secure access to a limited, high-level summary of their lab results, with the ability to revoke access at any time. Surfaced through t
  name: Function Health ChatGPT App
  slug: function-health-chatgpt-app
artifact_total: 10
collections:
- collection_type: open
  name: Function Health API
  slug: open-function-health
common:
- group: company
  title: ''
  type: Blog
  url: https://www.functionhealth.com/newsroom
- group: auth
  href: https://artifacts.apis.io/function-health/security/function-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/function-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/function-health/security/function-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/function-health-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/function-health
- group: company
  title: ''
  type: Website
  url: https://www.functionhealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.functionhealth.com/faqs
- group: commercial
  href: https://artifacts.apis.io/function-health/plans/function-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/function-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/function-health/rate-limits/function-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/function-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/function-health/finops/function-health-finops.yml
  title: ''
  type: FinOps
  url: finops/function-health-finops.yml
- group: other
  href: https://artifacts.apis.io/function-health/compliance/function-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/function-health-compliance.yml
created: '2026-06-20'
description: Function Health is a consumer longevity and preventive-health membership that runs 100+ lab biomarkers twice a year through Quest Diagnostics, adds clinician review, a biological age calculation, and an AI health companion via a web and mobile dashboard. As of this catalog Function Health does not publish a public or partner developer API; member data is accessed through the member dashboard, PDF export, in-product Connected Apps (wearable sync), and an opt-in ChatGPT app that shares a high-level summary of results.
finops:
- has_sources: true
  method: generated
  name: Function Health Finops
  primary_unit: ''
  service_category: Healthcare
  slug: function-health-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/function-health.png
layout: provider
modified: '2026-10-06'
name: Function Health
nav: Providers
network: true
overview: 'Function Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Member Dashboard, Results Export, Connected Apps, and 1 more. Tagged areas include Health, Longevity, Lab Testing, Biomarkers, and Preventive Health.


  Function Health''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
plans:
- name: Function Health Plans Pricing
  plan_count: 2
  slug: function-health-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Function Health Rate Limits
  slug: function-health-rate-limits
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 12.1
      score: 6.4
      weight: 0.15
    base: 23.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.57
  coverage:
    artifact_dirs: 12
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 22.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/function-health/function-health-2026-10-11T185705.png
security:
- kind: domain-security
  name: Function Health Domain Security
  slug: function-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Function Health Trust Center
  slug: function-health-trust-center
  summary_line: SOC 2, HIPAA
slug: function-health
tags:
- Health
- Longevity
- Lab Testing
- Biomarkers
- Preventive Health
- Consumer Health
website: https://www.functionhealth.com
---
