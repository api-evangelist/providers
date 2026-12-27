---
access_model:
  confidence: low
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/finch-legal/security/finch-legal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finch-legal-domain-security.yml
- group: design
  href: https://artifacts.apis.io/finch-legal/conformance/finch-legal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finch-legal-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.finchlegal.com/
- group: company
  title: ''
  type: Blog
  url: https://www.finchlegal.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/66f4b6ca1558531e5e5a3575/697297c0420e163f0a4ed370_Privacy%20Notice%20Update_1.22.26.pdf
- group: company
  title: ''
  type: Careers
  url: https://www.finchlegal.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/finchlegal
- group: company
  title: ''
  type: Website
  url: https://www.finchlegal.com/
- group: other
  href: https://artifacts.apis.io/finch-legal/privacy/finch-legal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finch-legal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finch-legal/compliance/finch-legal-compliance.yml
  title: ''
  type: Attestations
  url: compliance/finch-legal-compliance.yml
created: '2026-07-17'
description: Finch Legal (Finch) is an AI-powered pre-litigation platform built for personal injury law firms, combining US-based expert legal operators with AI agents to run cases on autopilot from intake through demand. Its services span 24/7 bilingual intake and client sign-up, insurance claim and police-report retrieval, treatment tracking with client check-ins, and expert-reviewed demand-letter generation, with beta capabilities for medical chronologies and litigation support. Finch writes updates directly into a firm's existing case-management system rather than adding a new tool, integrating with Filevine, Smokeball, Litify, Neos, SmartAdvocate, MyCase, Clio, Casepeer, and Cloudlex. The company is SOC 2 certified, headquartered in New York City, and backed by venture investors. Finch exposes no public developer API, documentation, or SDK at this time; this profile captures its identity and security posture.
image: https://cdn.prod.website-files.com/66f4b6ca1558531e5e5a3575/6736790acf12bcb8064b9a00_finch-og.png
layout: provider
modified: '2026-07-19'
name: Finch Legal
nav: Providers
network: true
overview: 'Finch Legal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Legal, Legal Tech, and Personal Injury.


  Finch Legal''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 11.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finch-legal/finch-legal-2026-07-25T214510.png
security:
- kind: domain-security
  name: Finch Legal Domain Security
  slug: finch-legal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finch-legal
tags:
- Company
- Artificial Intelligence
- Legal
- Legal Tech
- Personal Injury
- Legal Operations
- Automation
- Case Management
website: https://www.finchlegal.com/
---
