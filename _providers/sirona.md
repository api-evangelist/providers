---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sirona/plans/sirona-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sirona-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://sironamedical.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sironamedical.com/solutions/developers
- group: company
  title: ''
  type: Blog
  url: https://sironamedical.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sironamedical.com/pro
- group: start
  title: ''
  type: SignUp
  url: https://sironamedical.com/see-sirona
- group: operate
  title: ''
  type: Support
  url: https://sironamedical.com/solutions/24-7-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sironamedical.com/website-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sironamedical.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sironamedical
- group: auth
  title: ''
  type: Compliance
  url: https://sironamedical.com/solutions/security-regulatory-compliance
- group: auth
  href: https://artifacts.apis.io/sirona/security/sirona-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sirona-trust-center.yml
- group: design
  href: https://artifacts.apis.io/sirona/conformance/sirona-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sirona-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sirona/security/sirona-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sirona-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sirona/llms/sirona-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sirona-llms.txt
- group: other
  href: https://artifacts.apis.io/sirona/privacy/sirona-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sirona-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sirona/compliance/sirona-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sirona-compliance.yml
- group: other
  href: https://artifacts.apis.io/sirona/eligibility/sirona-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sirona-eligibility.yml
created: '2026-07-17'
description: Sirona Medical builds RadOS, the Radiology Operating System — a cloud-native platform that replaces the fragmented legacy radiology IT stack (separate PACS, reporter, diagnostic viewer, and worklist) with one integrated, browser-based system for radiologists and radiology practices. The platform unifies DICOM imaging, structured reports, worklist state, clinical context, and live events behind a single data layer, adds platform AI (auto-impressions, hanging protocols, quality assist, and orchestration of third-party FDA-cleared algorithms), and integrates via managed DICOM, HL7, and FHIR. It is an FDA Class I device platform, SOC 2 Type II certified for six consecutive years, and HIPAA compliant. A public developer surface (the RadOS/Amplify SDK plus a GraphQL API) is announced as on the roadmap; no shipped public API exists yet. Backed by 8vc.
image: https://sironamedical.com/og?title=Sirona%20Medical
layout: provider
modified: '2026-07-21'
name: Sirona Medical
nav: Providers
network: true
overview: 'Sirona Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Imaging, Radiology, and PACS.


  Sirona Medical''s developer surface includes engineering blog, pricing, signup flow, support, and 14 more developer resources.'
plans:
- name: Sirona Medical Plans Pricing
  plan_count: 0
  slug: sirona-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 12.1
      score: 21.7
      weight: 0.15
    base: 23.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.97
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 25.0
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
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sirona/sirona-2026-09-02T155650.png
security:
- kind: domain-security
  name: Sirona Medical Domain Security
  slug: sirona-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sirona Medical Trust Center
  slug: sirona-trust-center
  summary_line: FDA Class I, SOC 2 Type II, HIPAA
slug: sirona
tags:
- Company
- Healthcare
- Medical Imaging
- Radiology
- PACS
- DICOM
- HL7
- FHIR
- Cloud
- Artificial Intelligence
- Health IT
website: https://sironamedical.com
---
