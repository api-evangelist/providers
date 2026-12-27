---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/supira-medical/security/supira-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supira-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supiramedical.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supiramedical.com/privacy-statement-us/
- group: company
  title: ''
  type: Press
  url: https://supiramedical.com/category/press-releases/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/supira-medical
- group: other
  title: ''
  type: Listing
  url: https://forgeglobal.com/supira-medical_stock/
- group: agent
  href: https://artifacts.apis.io/supira-medical/llms/supira-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supira-medical-llms.txt
- group: other
  href: https://artifacts.apis.io/supira-medical/privacy/supira-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/supira-medical-privacy-policy.yml
coverage:
  checked: '2026-08-29'
  detail: Supira Medical manufactures a catheter-based percutaneous heart pump, not software — no api/developer/docs/portal/status subdomain of supiramedical.com resolves in DNS at all, and the marketing site (a WordPress instance behind a SiteGround sg-captcha that answers HTTP 202 on every path) advertises no developer program, SDK, or integration.
  evidence:
  - status: 0
    url: https://api.supiramedical.com/
  - status: 202
    url: https://supiramedical.com/.well-known/api-catalog
  - status: 202
    url: https://supiramedical.com/
  reason: not-a-software-company
  state: none
created: '2026-08-29'
description: Supira Medical, Inc. is a clinical-stage medical device company in Los Gatos, California, and a portfolio company of the Shifamed medtech innovation hub. It is developing a next-generation percutaneous ventricular assist device (pVAD) — a catheter-based blood pump delivered through a 10 French (approximately 3.3 mm) sheath — intended to provide temporary cardiovascular hemodynamic support for patients undergoing high-risk percutaneous coronary intervention (HRPCI) and for patients in cardiogenic shock. The system has received FDA Breakthrough Device Designation and is in U.S. clinical study. The company is privately held and has raised capital through Series A–E financings led by investors including Cormorant Asset Management and The Capital Partnership. Supira Medical builds implantable and catheter-based hardware; it does not operate a public developer program, publish machine-readable API descriptions, or ship client libraries, and no public API surface was found for it.
layout: provider
modified: '2026-08-29'
name: Supira Medical
nav: Providers
network: true
overview: Supira Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Cardiovascular, and Heart Pump.
random_paper: 24
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.96
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supira-medical/supira-medical-2026-09-02T161258.png
security:
- kind: domain-security
  name: Supira Medical Domain Security
  slug: supira-medical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: supira-medical
tags:
- Company
- Medical Devices
- Healthcare
- Cardiovascular
- Heart Pump
- Clinical Stage
- Medical Technology
- Private Company
website: https://supiramedical.com/
---
