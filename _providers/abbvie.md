---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 16
common:
- group: auth
  href: https://artifacts.apis.io/abbvie/security/abbvie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/abbvie-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://cvd.abbvie.com/
- group: agent
  href: https://artifacts.apis.io/abbvie/llms/abbvie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abbvie-llms.txt
- group: commercial
  href: https://artifacts.apis.io/abbvie/plans/abbvie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abbvie-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/abbvie/rate-limits/abbvie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abbvie-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/abbvie/security/abbvie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abbvie-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AbbVie
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/abbvie
- group: company
  title: ''
  type: Website
  url: https://www.abbvie.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.abbvie.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.abbvie.com/terms-of-use.html
- group: company
  title: ''
  type: Blog
  url: https://news.abbvie.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.abbvie.com/contact-us.html
- group: commercial
  href: https://artifacts.apis.io/abbvie/terms/abbvie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abbvie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abbvie/privacy/abbvie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abbvie-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/abbvie/data-license/abbvie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/abbvie-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: 'AbbVie runs a live Apigee Edge gateway at api.abbvie.com that answers every path with "Unable to identify proxy for host: secure" — real API infrastructure with no public proxy, no developer portal, no reference, and a verified GitHub organization carrying zero public repositories.'
  evidence:
  - status: 404
    url: https://api.abbvie.com/openapi.json
  - status: 200
    url: https://api.github.com/orgs/AbbVie
  - status: 200
    url: https://www.abbvieclinicaltrials.com/.well-known/api-catalog
  - status: 403
    url: https://www.abbvie.com/
  reason: no-developer-program
  state: none
created: '2024-01-15'
description: AbbVie is a research-based biopharmaceutical company that discovers, develops, manufactures, and markets advanced therapies in immunology, oncology, neuroscience, and other specialty areas. AbbVie's portfolio includes treatments for autoimmune diseases, various cancers, neurological disorders, and aesthetics through the Allergan Aesthetics portfolio.
features:
- description: Treatments for rheumatoid arthritis, psoriasis, IBD, and other immune-mediated diseases including Humira and Skyrizi
  name: Immunology Portfolio
- description: Hematologic malignancy treatments and solid tumor therapies including Imbruvica and Venclexta
  name: Oncology Pipeline
- description: Treatments for Parkinson's disease, migraine, and psychiatric conditions
  name: Neuroscience Therapeutics
- description: Medical aesthetics products through the Allergan Aesthetics portfolio
  name: Aesthetics Division
- description: Research-based drug discovery leveraging genomics, proteomics, and AI/ML approaches
  name: Drug Discovery Research
image: /assets/icons/abbvie.png
integrations:
- description: Integration with EHR systems for clinical data exchange and prescribing information
  name: Electronic Health Records
- description: Integration with CTMS platforms for clinical trial data collection and management
  name: Clinical Trial Management
- description: Integration with pharmacy and insurance systems for patient access programs
  name: Patient Assistance Programs
layout: provider
modified: '2026-08-29'
name: AbbVie
nav: Providers
network: true
overview: 'AbbVie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceuticals, Biopharmaceutical, Healthcare, Life Sciences, and Drug Discovery.


  AbbVie''s developer surface includes engineering blog and 15 more developer resources.'
plans:
- name: AbbVie Plans Pricing
  plan_count: 0
  slug: abbvie-plans-pricing
press:
- date: ''
  title: Areas of Innovation
  url: https://www.abbvie.com/science/areas-of-innovation.html
- date: ''
  title: Three ways AI is changing drug discovery at AbbVie
  url: https://www.abbvie.com/who-we-are/our-stories/three-ways-ai-is-changing-drug-discovery-at-abbvie.html
- date: ''
  title: AI & Data Convergence
  url: https://www.abbvie.com/science/areas-of-innovation/ai-and-data-convergence.html
- date: ''
  title: AbbVie and BigHat Biosciences Announce Research ...
  url: https://www.prnewswire.com/news-releases/abbvie-and-bighat-biosciences-announce-research-collaboration-to-leverage-artificial-intelligence-and-machine-learning-to-discover-next-generation-therapeutic-antibodies-302006127.html
- date: ''
  title: Artificial Intelligence at AbbVie - Two Use Cases
  url: https://emerj.com/artificial-intelligence-at-abbvie-two-use-cases/
random_paper: 17
rate_limits:
- limit_count: 0
  name: AbbVie Rate Limits
  slug: abbvie-rate-limits
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 11.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.27
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abbvie/abbvie-2026-06-20T163132.png
security:
- kind: domain-security
  name: AbbVie Domain Security
  slug: abbvie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AbbVie Vulnerability Disclosure
  slug: abbvie-vulnerability-disclosure
  summary_line: Hackerone
slug: abbvie
tags:
- Pharmaceuticals
- Biopharmaceutical
- Healthcare
- Life Sciences
- Drug Discovery
- Fortune 500
use_cases:
- description: Access clinical trial results and outcomes data for research and regulatory submissions
  name: Clinical Trial Data
- description: Connect patient access programs and medication assistance with healthcare systems
  name: Patient Support Programs
- description: Provide healthcare professionals with product information and medical affairs resources
  name: Healthcare Provider Portals
- description: Collect and analyze real-world patient data for post-market surveillance
  name: Real World Evidence
website: https://www.abbvie.com/
---
