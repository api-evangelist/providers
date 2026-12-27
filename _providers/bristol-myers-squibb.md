---
access_model:
  confidence: medium
  gated: private
  gated_source:
  - apis
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: BMS Medical Information Online provides US healthcare providers with prescribing information, medical inquiry submission, and product/regimen libraries for BMS medicines across oncology, hematology, i
  name: BMS Medical Information Portal
  provenance: unpublished
  slug: medical-information-api
- description: BMS Clinical Trials is the clinical trial search and enrollment platform for patients and caregivers looking for Bristol Myers Squibb sponsored studies. It was formerly published as BMS Study Connect;
  name: BMS Study Connect
  provenance: unpublished
  slug: study-connect
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/bristol-myers-squibb/security/bristol-myers-squibb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bristol-myers-squibb-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BristolMyersSquibb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bristol-myers-squibb
- group: company
  title: ''
  type: Website
  url: https://www.bms.com
- group: other
  title: ''
  type: x-ResearchDataSharing
  url: https://www.bms.com/research-and-development/independent-research/data-sharing-request-process.html
- group: other
  title: ''
  type: x-BusinessDevelopment
  url: https://www.bms.com/our-company/partnerships-and-business-development.html
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.bms.com
- group: build
  href: https://artifacts.apis.io/bristol-myers-squibb/packages/bristol-myers-squibb-packages.yml
  title: ''
  type: Packages
  url: packages/bristol-myers-squibb-packages.yml
- group: design
  href: https://artifacts.apis.io/bristol-myers-squibb/conformance/bristol-myers-squibb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bristol-myers-squibb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bristol-myers-squibb/llms/bristol-myers-squibb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bristol-myers-squibb-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bristol-myers-squibb/plans/bristol-myers-squibb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bristol-myers-squibb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bristol-myers-squibb/rate-limits/bristol-myers-squibb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bristol-myers-squibb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bristol-myers-squibb/finops/bristol-myers-squibb-finops.yml
  title: ''
  type: FinOps
  url: finops/bristol-myers-squibb-finops.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bms.com/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bms.com/legal-notice.html
- group: company
  title: ''
  type: Blog
  url: https://www.bms.com/life-and-science.html
- group: start
  title: ''
  type: x-ClinicalTrials
  url: https://www.bms.com/research-and-development/clinical-trials.html
- group: commercial
  href: https://artifacts.apis.io/bristol-myers-squibb/terms/bristol-myers-squibb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bristol-myers-squibb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bristol-myers-squibb/privacy/bristol-myers-squibb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bristol-myers-squibb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bristol-myers-squibb/eligibility/bristol-myers-squibb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bristol-myers-squibb-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bristol-myers-squibb/data-license/bristol-myers-squibb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bristol-myers-squibb-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bristolmyerssquibb/blockr.ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bristolmyerssquibb/blockr.assistant
created: '2026-03-21'
description: Bristol Myers Squibb (BMS) is a global Fortune 500 biopharmaceutical company committed to discovering, developing, and delivering innovative medicines for patients with serious diseases. BMS focuses on oncology, immunology, cardiovascular, fibrosis, and cell therapy (CAR T). The company operates BMS Study Connect for clinical trial recruitment, a Medical Information portal for healthcare providers, and the BMS Business Development platform for research partnerships and data sharing. BMS actively pursues technology partnerships in protein degradation, advanced treatment modalities, and digital health.
finops:
- has_sources: true
  method: generated
  name: Bristol Myers Squibb Finops
  primary_unit: agreement
  service_category: Pharmaceutical
  slug: bristol-myers-squibb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bristol-myers-squibb.png
layout: provider
modified: '2026-09-04'
name: Bristol Myers Squibb
nav: Providers
network: true
overview: 'Bristol Myers Squibb publishes no API. The 2 entries listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Pharmaceuticals, Biopharmaceutical, Oncology, Immunology, and Cardiovascular.


  Bristol Myers Squibb''s developer surface includes engineering blog and 22 more developer resources.'
plans:
- name: Bristol Myers Squibb Plans Pricing
  plan_count: 0
  slug: bristol-myers-squibb-plans-pricing
press:
- date: ''
  title: 'Science Firsthand: Predicting new possibilities in drug ...'
  url: https://www.bms.com/life-and-science/science/predictive-molecule-invention.html
- date: ''
  title: Corporate news details
  url: https://news.bms.com/news/details/2026/Bristol-Myers-Squibb-Announces-Strategic-Agreement-with-Anthropic-to-Position-Claude-Enterprise-as-the-Shared-Intelligence-Platform-Across-Its-Global-Operations/default.aspx
- date: ''
  title: Tempus Expands Strategic Collaboration with Bristol Myers ...
  url: https://www.tempus.com/news/pr/tempus-expands-strategic-collaboration-with-bristol-myers-squibb-to-enhance-the-probability-of-success-across-clinical-development-programs-in-oncology-and-neuroscience/?srsltid=AfmBOopP82Z39HypdcQ5atFZGKjb7FN-dLZrhJlFnEOjfYJoRTGxSec5
- date: ''
  title: Evinova, Bristol Myers Squibb Partner to Apply AI to Global ...
  url: https://www.appliedclinicaltrialsonline.com/view/evinova-bristol-myers-squibb-partner-ai-global-clinical-development
- date: ''
  title: Our technologies
  url: https://www.bms.com/about-us/our-company/our-technologies.html
random_paper: 23
rate_limits:
- limit_count: 0
  name: Bristol Myers Squibb Rate Limits
  slug: bristol-myers-squibb-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 17.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.92
  coverage:
    artifact_dirs: 20
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 17.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bristol-myers-squibb/bristol-myers-squibb-2026-06-20T173708.png
security:
- kind: domain-security
  name: Bristol Myers Squibb Domain Security
  slug: bristol-myers-squibb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bristol-myers-squibb
tags:
- Pharmaceuticals
- Biopharmaceutical
- Oncology
- Immunology
- Cardiovascular
- Clinical Trials
- Digital Health
- Fortune 500
website: https://www.bms.com
---
