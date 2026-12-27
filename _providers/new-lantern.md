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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://newlantern.ai
- group: company
  title: ''
  type: Blog
  url: https://www.newlantern.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.newlantern.ai/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.newlantern.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.newlantern.ai/legal/terms-of-service
- group: agent
  href: https://artifacts.apis.io/new-lantern/llms/new-lantern-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/new-lantern-llms.txt
- group: auth
  href: https://artifacts.apis.io/new-lantern/security/new-lantern-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/new-lantern-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/new-lantern/terms/new-lantern-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/new-lantern-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/new-lantern/privacy/new-lantern-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/new-lantern-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/new-lantern/data-license/new-lantern-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/new-lantern-data-license.yml
created: '2026-07-17'
description: New Lantern is a cloud-native, AI-native radiology platform that unifies the worklist, PACS/DICOM viewer, and AI-powered reporting into a single browser-based workspace, replacing the fragmented multi-system software stack most radiology practices run today. Its cloud-native DICOM viewer offers 3D/MPR/MIP reconstruction, mammography and PET/CT modes, and AI hanging protocols; its Curie AI reporting assistant drafts reports that a licensed radiologist reviews, edits, and signs; and NL-Vox provides radiology-tuned speech recognition, alongside intelligent worklist and case distribution, analytics, and native Epic/Oracle Health EHR integration. Founded in 2021 and headquartered in San Francisco, New Lantern is backed by a $19M Series A led by Benchmark and is FDA registered as a Class I medical image communications device (21 CFR 892.2020). New Lantern does not currently expose a public developer API; this profile captures its company identity and public web/security posture.
image: https://framerusercontent.com/images/iNKsDb3FsuBzDtrLSQWRaPUoqig.png
layout: provider
modified: '2026-07-20'
name: New Lantern
nav: Providers
network: true
overview: 'New Lantern is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Radiology, Medical Imaging, Healthcare, and PACS.


  New Lantern''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/new-lantern/new-lantern-2026-08-07T185132.png
security:
- kind: domain-security
  name: New Lantern Domain Security
  slug: new-lantern-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: new-lantern
tags:
- Company
- Radiology
- Medical Imaging
- Healthcare
- PACS
- DICOM
- Artificial Intelligence
- Health IT
- Radiology Reporting
- Clinical Software
website: https://newlantern.ai
---
