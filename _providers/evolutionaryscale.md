---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: EvolutionaryScale Agentic Access
  operation_count: 11
  slug: evolutionaryscale-agentic-access
  summary_line: 11 operations · 10 acting
api_count: 3
apis:
- description: Official Python SDK packaging ESM3 and ESM Cambrian model loaders, the `ESMProtein` multi-track data model, generation/sampling configurations, structure tokenization utilities, and a `forge.client()`
  name: EvolutionaryScale ESM Python SDK
  slug: esm-python-sdk
- baseURL: https://forge.evolutionaryscale.ai
  baseurl_source: spec
  description: Sequence-only tokenization and representation extraction.
  name: EvolutionaryScale Embeddings API
  slug: evolutionaryscale-embeddings-api
- baseURL: https://forge.evolutionaryscale.ai
  baseurl_source: spec
  description: Tokenize ESMProtein objects into ESMProteinTensor inputs (and back).
  name: EvolutionaryScale Encoding API
  slug: evolutionaryscale-encoding-api
- baseURL: https://forge.evolutionaryscale.ai
  baseurl_source: spec
  description: Generate proteins across sequence, structure, and function tracks.
  name: EvolutionaryScale Generation API
  slug: evolutionaryscale-generation-api
- baseURL: https://forge.evolutionaryscale.ai
  baseurl_source: spec
  description: Fetch multiple sequence alignments used by structure predictors.
  name: EvolutionaryScale MSA API
  slug: evolutionaryscale-msa-api
- baseURL: https://forge.evolutionaryscale.ai
  baseurl_source: spec
  description: Low-level forward passes with logits and sampling control.
  name: EvolutionaryScale Sampling API
  slug: evolutionaryscale-sampling-api
- baseURL: https://forge.evolutionaryscale.ai
  baseurl_source: spec
  description: Predict protein backbone coordinates from sequence and back.
  name: EvolutionaryScale Structure API
  slug: evolutionaryscale-structure-api
artifact_total: 31
collections:
- collection_type: open
  name: EvolutionaryScale Forge ESM3 Embeddings API
  slug: open-evolutionaryscale-embeddings-api
- collection_type: open
  name: EvolutionaryScale Forge ESM3 Embeddings Encoding API
  slug: open-evolutionaryscale-encoding-api
- collection_type: open
  name: EvolutionaryScale Forge ESM3 API
  slug: open-evolutionaryscale-forge-esm3-api
- collection_type: open
  name: EvolutionaryScale Forge ESM Cambrian API
  slug: open-evolutionaryscale-forge-esmc-api
- collection_type: open
  name: EvolutionaryScale Forge Folding API
  slug: open-evolutionaryscale-forge-folding-api
- collection_type: open
  name: EvolutionaryScale Forge ESM3 Embeddings Generation API
  slug: open-evolutionaryscale-generation-api
- collection_type: open
  name: EvolutionaryScale Forge ESM3 Embeddings MSA API
  slug: open-evolutionaryscale-msa-api
- collection_type: open
  name: EvolutionaryScale Forge ESM3 Embeddings Sampling API
  slug: open-evolutionaryscale-sampling-api
- collection_type: open
  name: EvolutionaryScale Forge ESM3 Embeddings Structure API
  slug: open-evolutionaryscale-structure-api
common:
- group: commercial
  href: https://artifacts.apis.io/evolutionaryscale/plans/evolutionaryscale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evolutionaryscale-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/evolutionaryscale/rate-limits/evolutionaryscale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evolutionaryscale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evolutionaryscale/finops/evolutionaryscale-finops.yml
  title: ''
  type: FinOps
  url: finops/evolutionaryscale-finops.yml
- group: company
  title: ''
  type: Website
  url: https://evolutionaryscale.ai
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Biohub/esm/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Biohub/esm/releases
- group: agent
  href: https://artifacts.apis.io/evolutionaryscale/agentic-access/evolutionaryscale-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evolutionaryscale-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/evolutionaryscale/security/evolutionaryscale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evolutionaryscale-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/evolutionaryscale/authentication/evolutionaryscale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evolutionaryscale-authentication.yml
created: '2026-05-24'
description: EvolutionaryScale is a New York-based biology foundation model lab spun out of Meta AI's ESM team that develops AI to deepen scientific understanding of biology. Its flagship ESM3 model is a multimodal generative protein language model that reasons jointly across sequence, structure, and function, scaling to 98B parameters trained on 771B tokens from 2.78B natural proteins. The companion ESM Cambrian (ESM C) family provides protein representation learning at 300M–6B parameters as a performant ESM2 replacement. Models are accessible via the hosted Forge inference API (forge.evolutionaryscale.ai), an open-source Python SDK (`pip install esm`), open weights on Hugging Face, and AWS Marketplace (SageMaker, NVIDIA BioNeMo and NIM). EvolutionaryScale was integrated into the Biohub organization in 2025; the ESM SDK now lives at github.com/Biohub/esm.
examples:
- key_count: 2
  name: EvolutionaryScale Forge Esmc Logits Example
  slug: evolutionaryscale-forge-esmc-logits-example
- key_count: 2
  name: EvolutionaryScale Forge Fold Example
  slug: evolutionaryscale-forge-fold-example
- key_count: 2
  name: EvolutionaryScale Forge Generate Example
  slug: evolutionaryscale-forge-generate-example
finops:
- has_sources: true
  method: generated
  name: EvolutionaryScale Finops
  primary_unit: request
  service_category: AI and Machine Learning
  slug: evolutionaryscale-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/evolutionaryscale.png
json_schemas:
- name: EvolutionaryScale ESMProtein
  property_count: 7
  slug: evolutionaryscale-esm-protein
- name: EvolutionaryScale GenerationConfig
  property_count: 7
  slug: evolutionaryscale-generation-config
- name: EvolutionaryScale LogitsOutput
  property_count: 3
  slug: evolutionaryscale-logits-output
jsonld:
- class_count: 0
  name: Evolutionaryscale Context
  property_count: 5
  slug: evolutionaryscale-context
layout: provider
modified: '2026-09-16'
name: EvolutionaryScale
nav: Providers
network: true
overview: 'EvolutionaryScale publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Embeddings API, Encoding API, Generation API, and 4 more. Tagged areas include Artificial Intelligence, Biology, Bioinformatics, Computational Biology, and Drug Discovery.


  The EvolutionaryScale catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  EvolutionaryScale''s developer surface includes authentication and 8 more developer resources.'
plans:
- name: EvolutionaryScale Plans Pricing
  plan_count: 4
  slug: evolutionaryscale-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 7
  name: EvolutionaryScale Rate Limits
  slug: evolutionaryscale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: EvolutionaryScale — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: evolutionaryscale-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: EvolutionaryScale API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: evolutionaryscale-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.28
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.5
    catalog_earned_first_party: 0.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 75.3
    developer_ergonomics: 18.6
    discoverability: 62.5
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/evolutionaryscale/evolutionaryscale-2026-06-20T180917.png
security:
- kind: authentication
  name: EvolutionaryScale Authentication
  slug: evolutionaryscale-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: EvolutionaryScale Domain Security
  slug: evolutionaryscale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evolutionaryscale
tags:
- Artificial Intelligence
- Biology
- Bioinformatics
- Computational Biology
- Drug Discovery
- ESM
- ESM3
- ESM Cambrian
- Foundation Models
- Generative Biology
- Life Sciences
- Machine Learning
- Protein Design
- Protein Folding
- Protein Language Models
- Proteins
- Representation Learning
- Structure Prediction
website: https://evolutionaryscale.ai
---
