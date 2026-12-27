---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/aktana/rate-limits/aktana-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aktana-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/aktana/security/aktana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aktana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pharmaforceiq.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pharmaforceiq.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://pharmaforceiq.com/resource-center/
- group: operate
  title: ''
  type: Support
  url: https://pharmaforceiq.com/contact/
- group: auth
  href: https://artifacts.apis.io/aktana/security/aktana-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aktana-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pharmaforceiq.com/security-center/
- group: company
  title: ''
  type: Partners
  url: https://pharmaforceiq.com/partners-integrations/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pfiq/
- group: design
  href: https://artifacts.apis.io/aktana/conformance/aktana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aktana-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/aktana/plans/aktana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aktana-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000FAMlzUAH
- group: start
  title: ''
  type: Login
  url: https://app.pharmaforceiq.com/login
- group: agent
  href: https://artifacts.apis.io/aktana/llms/aktana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aktana-llms.txt
coverage:
  checked: '2026-08-13'
  detail: The only integration surface — the Aktana Omnichannel Data Interface — is sold and implemented as a professional-services engagement, so its product page publishes a schema layer and pre-built adapters in prose with no endpoint, schema or auth reference, and every CTA on the site routes to /request-a-demo/; the customer help center at support.aktana.com sits behind a Cloudflare bot challenge.
  evidence:
  - status: 200
    url: https://pharmaforceiq.com/aktana-omnichannel-data-interface/
  - status: 404
    url: https://pharmaforceiq.com/pricing/
  - status: 403
    url: https://support.aktana.com/hc/en-us
  - status: 404
    url: https://pharmaforceiq.com/openapi.json
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: 'Aktana is an AI-driven commercial engagement platform for the pharmaceutical and life-sciences industry, now operating as PharmaForceIQ (aktana.com redirects in full to pharmaforceiq.com). The platform provides real-time orchestration that coordinates digital and field marketing across channels ("optichannel") to drive measurable script lift and HCP (healthcare provider) adoption, with NPI-level dashboards tying engagement to outcomes for HCP marketing, DTC marketing, medical affairs, omnichannel, sales, and commercial-leadership teams. The company was surfaced as a portfolio company of Norwest Venture Partners. It publishes no public developer/API surface: integration is delivered as the Aktana Omnichannel Data Interface (a CRM-agnostic data schema layer with pre-built adapters for Salesforce, Veeva, Adobe Experience Manager, OCE, Tealium and Lytics) and as a Salesforce AppExchange managed package, both sold and implemented through sales engagements rather than documented
  for developers. This profile captures corporate identity, compliance posture (SOC 2 Type II, ISO 27001, HIPAA, CCPA, GDPR), published pricing, and web properties.'
image: https://pharmaforceiq.com/wp-content/uploads/2025/06/PharmaForceIQ_BuiltforLifeSciences.webp
layout: provider
modified: '2026-08-13'
name: Aktana (PharmaForceIQ)
nav: Providers
network: true
overview: 'Aktana (PharmaForceIQ) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Pharmaceuticals, HCP Engagement, and Marketing.


  Aktana (PharmaForceIQ)''s developer surface includes engineering blog, support, pricing, and 12 more developer resources.'
plans:
- name: Aktana (PharmaForceIQ) Plans Pricing
  plan_count: 1
  slug: aktana-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Aktana (PharmaForceIQ) Rate Limits
  slug: aktana-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 19.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.67
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 19.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aktana/aktana-2026-07-25T195518.png
security:
- kind: domain-security
  name: Aktana (PharmaForceIQ) Domain Security
  slug: aktana-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Aktana (PharmaForceIQ) Trust Center
  slug: aktana-trust-center
  summary_line: SOC 2 Type II, ISO 27001, HIPAA, CCPA, GDPR
slug: aktana
tags:
- Company
- Life Sciences
- Pharmaceuticals
- HCP Engagement
- Marketing
- Artificial Intelligence
- Omnichannel
- Commercial Operations
website: https://pharmaforceiq.com
---
