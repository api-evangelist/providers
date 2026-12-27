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
  url: https://www.latticehealthai.com/
- group: operate
  title: ''
  type: Contact
  url: mailto:christine@latticehealthai.com
- group: other
  title: Y Combinator company profile (Spring 2026)
  type: VentureCapital
  url: https://www.ycombinator.com/companies/lattice-health
- group: auth
  href: https://artifacts.apis.io/lattice-health/security/lattice-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lattice-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lattice-health/well-known/lattice-health-well-known.yml
  title: Well-known discovery probe (no documents published)
  type: WellKnownProbe
  url: well-known/lattice-health-well-known.yml
- group: design
  href: https://artifacts.apis.io/lattice-health/conformance/lattice-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lattice-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lattice-health/llms/lattice-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lattice-health-llms.txt
created: '2026-07-17'
description: Lattice Health is a Y Combinator (Spring 2026) healthcare company building AI governance as a managed service for hospitals. The platform sits beside an existing clinical stack and taps the HL7 and DICOM signals that deployed imaging and clinical AI models already emit, with no rip-and-replace integration, then continuously measures population drift (PSI), subgroup fairness disparity under HHS Section 1557, latency against target, and silent vendor model-update detection across every vendor model running in production. Rather than another dashboard, Lattice delivers a per-role signed PDF report each morning to IT directors, CMIO/CIO, and compliance officers, cryptographically signed with the institution's own signing key so any recipient, including outside counsel or a regulator, can verify the artifact offline with standard open-source tooling and no Lattice account or infrastructure. Radiologist thumbs-up/thumbs-down feedback on AI results is aggregated at model level and
  folded into the next morning's findings. The company positions itself around standards alignment (IHE UPS-RS work-list status, AI-Results and ERA classification, ONC HTI-1, FDA Predetermined Change Control Plan envelopes with automatic breach detection) and HIPAA-safe egress with a strict-mode PHI redactor, deployed on-premise or in the customer's private cloud so PHI stays behind the hospital firewall. As of this profile Lattice Health publishes no public developer portal, API documentation, machine-readable API specification, SDKs, or pricing; it is a pre-public-API company tracked here as an AI governance and clinical AI oversight lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lattice-health.png
layout: provider
modified: '2026-07-19'
name: Lattice Health
nav: Providers
network: true
overview: Lattice Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health IT, Artificial Intelligence, and AI Governance.
random_paper: 17
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 12.1
      score: 5.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.51
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lattice-health/lattice-health-2026-07-25T224608.png
security:
- kind: domain-security
  name: Lattice Health Domain Security
  slug: lattice-health-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lattice-health
tags:
- Company
- Healthcare
- Health IT
- Artificial Intelligence
- AI Governance
- Clinical AI
- Medical Imaging
- Radiology
- DICOM
- HL7
- Compliance
- Monitoring
- Observability
website: https://www.latticehealthai.com/
---
