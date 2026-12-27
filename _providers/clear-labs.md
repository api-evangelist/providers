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
- group: company
  title: ''
  type: Website
  url: https://www.clearlabs.com
- group: company
  title: ''
  type: Blog
  url: https://www.clearlabs.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.clearlabs.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clearlabs.com/termsofuse/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clearlabs.com/privacy/
- group: auth
  href: https://artifacts.apis.io/clear-labs/security/clear-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clear-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/clear-labs/llms/clear-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clear-labs-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clearlabs
- group: commercial
  href: https://artifacts.apis.io/clear-labs/terms/clear-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clear-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clear-labs/privacy/clear-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clear-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clear-labs/eligibility/clear-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clear-labs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clear-labs/data-license/clear-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clear-labs-data-license.yml
created: '2026-07-17'
description: Clear Labs builds automated next-generation sequencing (NGS) platforms that combine laboratory robotics, cloud software, and bioinformatics to deliver genomic data and actionable insights. Its product lines span oncology research (Clear Dx), infectious-disease and microbial genomics (Clear Ix), and food-safety pathogen testing (Clear Safety) for organisms such as Listeria and Salmonella. The company was surfaced as a portfolio company of GV, Menlo Ventures, and Wing Venture Capital and added to the API Evangelist network. Clear Labs publishes no public developer API, SDK, or documentation as of this profile; the record captures company identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clear-labs.png
layout: provider
modified: '2026-08-08'
name: Clear Labs
nav: Providers
network: true
overview: 'Clear Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Genomics, Next-Generation Sequencing, and Diagnostics.


  Clear Labs'' developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clear-labs/clear-labs-2026-07-25T205545.png
security:
- kind: domain-security
  name: Clear Labs Domain Security
  slug: clear-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: clear-labs
tags:
- Company
- Life Sciences
- Genomics
- Next-Generation Sequencing
- Diagnostics
- Food Safety
- Bioinformatics
- Molecular Diagnostics
website: https://www.clearlabs.com
---
