---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/pillar-biosciences/security/pillar-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pillar-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pillarbiosci.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pillarbiosci.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://www.pillarbiosci.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.pillarbiosci.com/company/pillar-news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pillarbiosci.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pillar-Biosciences-Inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pillar-biosciences
- group: build
  href: https://artifacts.apis.io/pillar-biosciences/packages/pillar-biosciences-packages.yml
  title: ''
  type: Packages
  url: packages/pillar-biosciences-packages.yml
- group: design
  href: https://artifacts.apis.io/pillar-biosciences/conformance/pillar-biosciences-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pillar-biosciences-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pillar-biosciences/conformance/pillar-biosciences-conformance.yml
  title: ''
  type: Compliance
  url: conformance/pillar-biosciences-conformance.yml
- group: operate
  href: https://artifacts.apis.io/pillar-biosciences/changelog/pillar-biosciences-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pillar-biosciences-changelog.yml
- group: design
  href: https://artifacts.apis.io/pillar-biosciences/lifecycle/pillar-biosciences-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pillar-biosciences-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/pillar-biosciences/plans/pillar-biosciences-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pillar-biosciences-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pillar-biosciences/llms/pillar-biosciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pillar-biosciences-llms.txt
- group: other
  href: https://artifacts.apis.io/pillar-biosciences/privacy/pillar-biosciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pillar-biosciences-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: Pillar sells NGS panels and the PiVAT analysis app, and PiVAT's own product page names its integration surface as bioinformatics FILE formats (FASTQ, BAM, VCF, PDF) rather than an API; the PiVAT app host answers HTTP 200 with the same 1,535-byte React SPA shell for /openapi.json and every other unknown path, and 403 for the whole /.well-known/ space, so there is no developer portal, contract or reference to read anywhere.
  evidence:
  - status: 200
    url: https://pivat.pillarbiosci.com/openapi.json
  - status: 403
    url: https://pivat.pillarbiosci.com/.well-known/agent-card.json
  - status: 404
    url: https://www.pillarbiosci.com/openapi.json
  - status: 404
    url: https://www.pillarbiosci.com/llms.txt
  - status: 200
    url: https://www.pillarbiosci.com/wp-sitemap-posts-page-1.xml
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: Pillar Biosciences is a Natick, Massachusetts molecular diagnostics company, founded in 2014, that develops targeted next-generation sequencing (NGS) solutions for precision oncology. Its proprietary SLIMamp (Stem-Loop Inhibition Mediated amplification) chemistry enables highly multiplexed, single-tube PCR library preparation from as little as 2.5 ng of DNA, and its oncoReveal panel portfolio covers solid tumour tissue, liquid biopsy, haematologic malignancy, BRCA/HRD/methylation and inherited disease testing, alongside an InheritReveal line and a VersaTile machine-learning panel-design platform. Sequencing data is processed by PiVAT (Pillar Variant Analysis Toolkit), a secondary-analysis pipeline available as a local install or a HIPAA-scoped cloud deployment, with optional OncoKB-powered tertiary reporting. Pillar ships both research-use-only kits and an IVD product line, and raised a $34.5M round led by Illumina in 2025. Pillar publishes no public API, SDK or developer program;
  PiVAT's integration surface is bioinformatics file formats (FASTQ, BAM, VCF, PDF) behind a customer login.
image: https://www.pillarbiosci.com/wp-content/uploads/elementor/thumbs/Pillar_biosciences_logo-scaled-rsdcx7op9xcoyh7jq90gxuj6f8dx4edt9do6jp6ees.png
layout: provider
modified: '2026-08-26'
name: Pillar Biosciences
nav: Providers
network: true
overview: 'Pillar Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Genomics, Molecular Diagnostics, and Next-Generation Sequencing.


  Pillar Biosciences'' developer surface includes documentation, support, engineering blog, changelog, and 12 more developer resources.'
plans:
- name: Pillar Biosciences Plans Pricing
  plan_count: 0
  slug: pillar-biosciences-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 12.1
      score: 14.0
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 15.4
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
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pillar-biosciences/pillar-biosciences-2026-09-02T151246.png
security:
- kind: domain-security
  name: Pillar Biosciences Domain Security
  slug: pillar-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pillar-biosciences
tags:
- Company
- Life Sciences
- Genomics
- Molecular Diagnostics
- Next-Generation Sequencing
- Precision Oncology
- Bioinformatics
- Healthcare
- Laboratory Software
website: https://www.pillarbiosci.com/
---
