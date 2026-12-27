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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 8.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/beacon-health/plans/beacon-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beacon-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/beacon-health/rate-limits/beacon-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beacon-health-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.beaconhealth.ai/
- group: start
  title: ''
  type: Login
  url: https://www.beaconhealth.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beaconhealth.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beaconhealth.ai/privacy
- group: operate
  title: ''
  type: Contact
  url: https://form.typeform.com/to/mJ8w6Xot
- group: company
  title: ''
  type: Crunchbase
  url: https://www.ycombinator.com/companies/beacon-health
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/beacon-health-ai/
- group: agent
  href: https://artifacts.apis.io/beacon-health/well-known/beacon-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beacon-health-well-known.yml
- group: auth
  href: https://artifacts.apis.io/beacon-health/security/beacon-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beacon-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/beacon-health/authentication/beacon-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beacon-health-authentication.yml
- group: design
  href: https://artifacts.apis.io/beacon-health/conformance/beacon-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beacon-health-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.beaconhealth.ai/
- group: auth
  href: https://artifacts.apis.io/beacon-health/security/beacon-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/beacon-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/beacon-health/security/beacon-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/beacon-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/beacon-health/security/beacon-health-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/beacon-health-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/beacon-health/lifecycle/beacon-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beacon-health-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/beacon-health/llms/beacon-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beacon-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/beacon-health/terms/beacon-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beacon-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beacon-health/privacy/beacon-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beacon-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beacon-health/compliance/beacon-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/beacon-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/beacon-health/eligibility/beacon-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beacon-health-eligibility.yml
coverage:
  checked: '2026-08-15'
  detail: Beacon Health ships software but only as a managed service — contract discovery probed 55 paths across www., api. and trust.beaconhealth.ai and found no OpenAPI, GraphQL, MCP or agent card, because the company's stated thesis is that its agents drive EHR user interfaces precisely where no usable API exists.
  evidence:
  - status: 404
    url: https://api.beaconhealth.ai/openapi.json
  - status: 404
    url: https://www.beaconhealth.ai/docs
  - status: 404
    url: https://api.beaconhealth.ai/.well-known/agent-card.json
  - status: 200
    url: https://api.beaconhealth.ai/.well-known/openid-configuration
  - status: 200
    url: https://trust.beaconhealth.ai/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Beacon Health (YC W26) is a San Francisco company building "AI employees" for primary care — autonomous agents that operate directly inside electronic health record systems the same way a human staff member does. Rather than integrating through an EHR vendor API, Beacon records a practice''s existing workflow in the EHR (navigation, clicks, data entry) and converts that recording into a reusable, deployable agent that runs at scale across the whole patient panel. The agents automate value-based-care back-office work: preventative and quality gap closure, pre-charting, prior authorizations, referrals, transition-of-care management, and HCC risk-adjustment coding. Beacon advertises coverage of AthenaHealth, Epic, Cerner, eClinicalWorks, MEDITECH, NextGen, Veradigm Allscripts and MEDENT, plus payer portals and other web applications. Founded in 2025 by Mark Pothen (CEO) and Obinna Akahara (CTO), the company operates as a HIPAA Business Associate under a BAA with each covered entity,
  and publishes a trust center at trust.beaconhealth.ai carrying a 56-control monitored control set, a named eight-vendor subprocessor list, and SOC 2 and HIPAA frameworks both declared in progress with no completed attestation. As of this profile Beacon Health publishes no public developer API, developer portal, API documentation, SDKs, or OpenAPI definition — the product is delivered as a managed agent workforce, not as a self-serve API.'
image: https://www.beaconhealth.ai/apple-touch-icon.png
layout: provider
modified: '2026-08-15'
name: Beacon Health
nav: Providers
network: true
overview: 'Beacon Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Primary Care, Value-Based Care, and Electronic Health Records.


  Beacon Health''s developer surface includes authentication and 22 more developer resources.'
plans:
- name: Beacon Health Plans Pricing
  plan_count: 0
  slug: beacon-health-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Beacon Health Rate Limits
  slug: beacon-health-rate-limits
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.58
      facet: regulatory
      mean: 12.1
      score: 29.3
      weight: 0.15
    base: 21.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.64
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 23.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beacon-health/beacon-health-2026-07-25T202509.png
security:
- kind: authentication
  name: Beacon Health Authentication
  slug: beacon-health-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: Beacon Health Domain Security
  slug: beacon-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Beacon Health Vulnerability Disclosure
  slug: beacon-health-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Beacon Health Trust Center
  slug: beacon-health-trust-center
  summary_line: trust center published
slug: beacon-health
tags:
- Company
- Healthcare
- Primary Care
- Value-Based Care
- Electronic Health Records
- Artificial Intelligence
- AI Agents
- Workflow Automation
- Risk Adjustment
- Prior Authorization
- HIPAA
- Y Combinator
website: https://www.beaconhealth.ai/
---
