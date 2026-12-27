---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Materials Project Agentic Access
  operation_count: 41
  slug: materials-project-agentic-access
  summary_line: 41 operations
api_count: 1
apis:
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: The Defect Tasks API from Materials Project — 1 operation(s) for defect tasks.
  name: Materials Project Defect Tasks API
  slug: materials-project-defect-tasks-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing computed data for a legacy molecule such as charge, electron affinity, and ionization energy. The unique identifier for a molecule is its `task_id` (e.g. `mol-45807`). See the `Molecul
  name: Materials Project JCESR Electrolyte Genome API
  slug: materials-project-jcesr-electrolyte-genome-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: The Materials Absorption API from Materials Project — 1 operation(s) for materials absorption.
  name: Materials Project Materials Absorption API
  slug: materials-project-materials-absorption-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route for retrevial of information about which hypothetical alloy(s) a given material might belong to, following the methodolgy discussed by [Woods-Robinson, Horton and Persson](https://arxiv.org/pdf/
  name: Materials Project Materials Alloys API
  slug: materials-project-materials-alloys-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route for "core" information associated with a given material in the Materials Project database. The unique identifier for a material is its `material_id` (e.g. `mp-149`). Core data in this context re
  name: Materials Project Materials API
  slug: materials-project-materials-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route for retrevial of bonding information for a given material.
  name: Materials Project Materials Bonds API
  slug: materials-project-materials-bonds-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: The Materials Chemical Environment API from Materials Project — 1 operation(s) for materials chemical environment.
  name: Materials Project Materials Chemical Environment API
  slug: materials-project-materials-chemical-environment-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing computed dielectric data for a material following the methodology discussed by [Petousis *et al.*](https://doi.org/10.1038/sdata.2016.134) Note that dielectric data has not been calcul
  name: Materials Project Materials Dielectric API
  slug: materials-project-materials-dielectric-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing computed elasticity data for a material following the methodology discussed by [de Jong *et al.*](https://doi.org/10.1038/sdata.2015.9) Note that elasticity data has not been calculate
  name: Materials Project Materials Elasticity API
  slug: materials-project-materials-elasticity-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing computed electrode data for a material following the methodology discussed by [Shen *et al.*](https://doi.org/10.1038/s41524-020-00422-3) Note that electrode data has not been calculat
  name: Materials Project Materials Electrodes API
  slug: materials-project-materials-electrodes-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Routes providing computed electronic structure related data for a material such as band gap and fermi level. Python objects for line-mode band structures, density of states, and fermi surfaces are als
  name: Materials Project Materials Electronic Structure API
  slug: materials-project-materials-electronic-structure-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing computed equations of state data for a material following the methodology discussed by [Latimer *et al.*](https://doi.org/10.1038/s41524-018-0091-x) Note that equations of state data h
  name: Materials Project Materials EOS API
  slug: materials-project-materials-eos-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing computed grain boundary data for a material following the methodology discussed by [Hui *et al.*](https://doi.org/10.1016/j.actamat.2019.12.030) Note that grain boundary data has not b
  name: Materials Project Materials Grain Boundaries API
  slug: materials-project-materials-grain-boundaries-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing computed magnetic ordering related data for a material following the methodology discussed by [Horton *et al.*](https://doi.org/10.1038/s41524-019-0199-7) Note that magnetic data has n
  name: Materials Project Materials Magnetism API
  slug: materials-project-materials-magnetism-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing computed oxidation state data for a material following the methodology employed by the [BVAnalyzer](https://pymatgen.org/pymatgen.analysis.bond_valence.html) in Pymatgen. Note that oxi
  name: Materials Project Materials Oxidation States API
  slug: materials-project-materials-oxidation-states-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: '**Under construction** Route providing computed phonon data for a material following the methodology discussed by [Petretto *et al.*](https://doi.org/10.1038/sdata.2018.65) Note that phonon data has n'
  name: Materials Project Materials Phonon API
  slug: materials-project-materials-phonon-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing computed piezoelectric data for a material following the methodology discussed by [de Jong *et al.*](https://doi.org/10.1038/sdata.2015.53) Note that piezoelectric data has not been ca
  name: Materials Project Materials Piezoelectric API
  slug: materials-project-materials-piezoelectric-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing provenance data for a material such as whether it is theoretical, its associated ICSD entries, and relevant references in literature. Note that provenance data may not be available for
  name: Materials Project Materials Provenance API
  slug: materials-project-materials-provenance-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: 'Route providing a computed text description for a material following the methodology discussed by [Ganose *et al.*](https://doi.org/10.1557/mrc.2019.94) Note that descriptions may not been calculated '
  name: Materials Project Materials Robocrystallographer API
  slug: materials-project-materials-robocrystallographer-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing a computed similarity metric between materials following the methodology discussed by Zimmerman *et al.* in [10.3389/fmats.2017.00034](https://doi.org/10.3389/fmats.2017.00034) and [10
  name: Materials Project Materials Similarity API
  slug: materials-project-materials-similarity-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing computed suggested substrate data for a material following the methodology discussed by [Ding *et al.*](https://doi.org/10.1021/acsami.6b01630) Note that substrate data has not been ca
  name: Materials Project Materials Substrates API
  slug: materials-project-materials-substrates-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing a large amount of amalgamated data for a material. This is constructed by combining subsets of data from many of the other API endpoints. The summary endpoint is very useful for perfor
  name: Materials Project Materials Summary API
  slug: materials-project-materials-summary-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing computed surface property data for a material following the methodology discussed by [Tran *et al.*](https://doi.org/10.1038/sdata.2016.80) Note that surface data has not been calculat
  name: Materials Project Materials Surface Properties API
  slug: materials-project-materials-surface-properties-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing a synthesis recipes for materials extracted from literature following the methodology discussed by [Kononova *et al.*](https://doi.org/10.1038/s41597-019-0224-1) Note that synthesis re
  name: Materials Project Materials Synthesis API
  slug: materials-project-materials-synthesis-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route for "core" information associated with a given calculation in the Materials Project database. Multiple calculations can ultimately be associated with a unique material, and are the source of its
  name: Materials Project Materials Tasks API
  slug: materials-project-materials-tasks-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing computed thermodynamic data for a material such as formation energy and energy above hull. Corrected energy values are also available that employ the schemes discussed by [Jain *et al.
  name: Materials Project Materials Thermo API
  slug: materials-project-materials-thermo-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing computed x-ray absorption spectroscopy data for a material following the methodology discussed by [Mathew *et al.*](https://doi.org/10.1038/sdata.2018.151) and [Chen *et al.*](https://
  name: Materials Project Materials XAS API
  slug: materials-project-materials-xas-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route for a summary of all data calculated on 'core' molecules in the Materials Project molecules database. See the `MoleculeSummaryDoc` schema for a full list of fields returned by this route.
  name: Materials Project Molecules Summary API
  slug: materials-project-molecules-summary-api
- baseURL: https://api.materialsproject.org
  baseurl_source: declared
  description: Route providing DOI and bibtex reference information for a material. Note that this data may not be available for all materials in the Materials Project database. See the `DOIDoc` schema for a full li
  name: Materials Project DO Is API
  slug: materials-project-dois-api
artifact_total: 67
collections:
- collection_type: open
  name: Materials Project Defect Tasks API
  slug: open-materials-project-defect-tasks-api
- collection_type: open
  name: Materials Project Defect Tasks DOIs API
  slug: open-materials-project-dois-api
- collection_type: open
  name: Materials Project Defect Tasks JCESR Electrolyte Genome API
  slug: open-materials-project-jcesr-electrolyte-genome-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Absorption API
  slug: open-materials-project-materials-absorption-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Alloys API
  slug: open-materials-project-materials-alloys-api
- collection_type: open
  name: Project Defect Tasks Materials API
  slug: open-materials-project-materials-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Bonds API
  slug: open-materials-project-materials-bonds-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Chemical Environment API
  slug: open-materials-project-materials-chemical-environment-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Dielectric API
  slug: open-materials-project-materials-dielectric-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Elasticity API
  slug: open-materials-project-materials-elasticity-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Electrodes API
  slug: open-materials-project-materials-electrodes-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Electronic Structure API
  slug: open-materials-project-materials-electronic-structure-api
- collection_type: open
  name: Materials Project Defect Tasks Materials EOS API
  slug: open-materials-project-materials-eos-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Grain Boundaries API
  slug: open-materials-project-materials-grain-boundaries-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Magnetism API
  slug: open-materials-project-materials-magnetism-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Oxidation States API
  slug: open-materials-project-materials-oxidation-states-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Phonon API
  slug: open-materials-project-materials-phonon-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Piezoelectric API
  slug: open-materials-project-materials-piezoelectric-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Provenance API
  slug: open-materials-project-materials-provenance-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Robocrystallographer API
  slug: open-materials-project-materials-robocrystallographer-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Similarity API
  slug: open-materials-project-materials-similarity-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Substrates API
  slug: open-materials-project-materials-substrates-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Summary API
  slug: open-materials-project-materials-summary-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Surface Properties API
  slug: open-materials-project-materials-surface-properties-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Synthesis API
  slug: open-materials-project-materials-synthesis-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Tasks API
  slug: open-materials-project-materials-tasks-api
- collection_type: open
  name: Materials Project Defect Tasks Materials Thermo API
  slug: open-materials-project-materials-thermo-api
- collection_type: open
  name: Materials Project Defect Tasks Materials XAS API
  slug: open-materials-project-materials-xas-api
- collection_type: open
  name: Materials Project Defect Tasks Molecules Summary API
  slug: open-materials-project-molecules-summary-api
- collection_type: open
  name: Materials Project API
  slug: open-materials-project
common:
- group: other
  href: https://artifacts.apis.io/materials-project/capabilities/materials-project-capability-edges.yml
  title: Materials Project Business Capability Map
  type: CapabilityMap
  url: capabilities/materials-project-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/materials-project/plans/materials-project-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/materials-project-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/materials-project/rate-limits/materials-project-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/materials-project-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/materials-project/finops/materials-project-finops.yml
  title: ''
  type: FinOps
  url: finops/materials-project-finops.yml
- group: company
  title: ''
  type: Website
  url: https://materialsproject.org
- group: agent
  href: https://artifacts.apis.io/materials-project/agentic-access/materials-project-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/materials-project-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/materials-project/security/materials-project-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/materials-project-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/materials-project/authentication/materials-project-authentication.yml
  title: ''
  type: Authentication
  url: authentication/materials-project-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://materialsproject.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.materialsproject.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/materialsproject
- group: start
  title: ''
  type: Signup
  url: https://materialsproject.org/login
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.materialsproject.org/llms.txt
created: '2025-02-06'
description: The Materials Project API provides direct access to the Materials Project database, a large-scale computational materials science database with data on tens of thousands of materials. The API is offered free of charge and supports machine learning, automated analysis, and bulk data downloads.
finops:
- has_sources: false
  method: generated
  name: Materials Project Finops
  primary_unit: request
  service_category: API
  slug: materials-project-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/materials-project.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.materialsproject.org over HTTP; 3 tools listed.
  name: Materials Project MCP Server
  slug: materials-project
modified: '2026-09-16'
name: Materials Project
nav: Providers
network: true
overview: 'Materials Project publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Defect Tasks API, JCESR Electrolyte Genome API, Materials Absorption API, and 26 more. Tagged areas include Chemistry, Materials Science, Physics, Research, and Scientific Computing.


  The Materials Project catalog on APIs.io includes 1 Spectral governance ruleset.


  Materials Project''s developer surface includes authentication, developer portal, documentation, signup flow, and 9 more developer resources.'
plans:
- name: Materials Project Plans Pricing
  plan_count: 3
  slug: materials-project-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Materials Project Rate Limits
  slug: materials-project-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Materials Project API Rules
  rule_count: 52
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 9
  slug: materials-project-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.32
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/materials-project/materials-project-2026-06-20T185036.png
security:
- kind: authentication
  name: Materials Project Authentication
  slug: materials-project-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Materials Project Domain Security
  slug: materials-project-domain-security
  summary_line: TLSv1.3
slug: materials-project
tags:
- Chemistry
- Materials Science
- Physics
- Research
- Scientific Computing
website: https://materialsproject.org
---
